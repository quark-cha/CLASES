"""Paquete y web de CLASES: pruebas locales, sin FTP ni Zenodo."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
import zipfile
from unittest.mock import Mock, patch
import types

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
import empaquetado


class PackageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(dir=ROOT)
        self.addCleanup(self.temp.cleanup)
        self.project = Path(self.temp.name)
        self.put('publica.py', '# Publicador local\n')
        self.put('README.md', '# Proyecto de prueba')
        self.put('src/example.py', 'print(1)\n')
        self.put('LICENCIAS.md', 'Víctor Estrada Díaz, textos CC BY-NC-SA 4.0; código HL3.')
        self.put('img/CLASES_mundo_matematico.png', b'png fixture')
        self.put('.env', 'SECRET_TEST_ONLY=not-a-real-secret')
        self.put('backups/old.md', 'obsolete fixture')
        self.put('src/example.py.bak', 'obsolete fixture')
        self.put('logs/session.txt', 'old fixture log')
        self.put('.git/HEAD', 'metadata excluded')
        self.put('pdfs/generated.pdf', b'generated')
        self.put('hashes.json', '{}')

    def put(self, relative, content):
        path = self.project / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode('utf-8') if isinstance(content, str) else content)

    def test_one_complete_zip_with_content_version_and_no_credentials_or_old_copies(self):
        package, metadata = empaquetado.preparar_paquete(self.project)
        self.assertEqual(list((self.project / 'zenodo').iterdir()), [package])
        self.assertEqual(len(metadata['version']), 64)
        self.assertNotIn('commit', metadata)
        self.assertEqual(empaquetado.verify_package(package), metadata)
        with zipfile.ZipFile(package) as archive:
            names = archive.namelist()
            for name in ['README.md', 'src/example.py', 'LICENCIAS.md', 'img/CLASES_mundo_matematico.png']:
                self.assertIn('CLASES/' + name, names)
            self.assertFalse(any('.git/' in n or '.env' in n or '.bak' in n or '/backups/' in n or '/logs/' in n for n in names))

    def test_same_version_is_byte_identical_and_does_not_rewrite_zip(self):
        package, _ = empaquetado.preparar_paquete(self.project)
        before = package.read_bytes(), package.stat().st_mtime_ns
        empaquetado.preparar_paquete(self.project)
        self.assertEqual(before, (package.read_bytes(), package.stat().st_mtime_ns))

    def test_local_edits_and_new_files_are_packaged_without_external_commands(self):
        package, before = empaquetado.preparar_paquete(self.project)
        self.put('README.md', '# Corrección actual')
        self.put('src/new.py', '# Archivo nuevo')
        with patch('subprocess.run', side_effect=AssertionError('No se permiten comandos externos')):
            current, metadata = empaquetado.preparar_paquete(self.project)
        self.assertEqual(package, current)
        self.assertNotEqual(before['version'], metadata['version'])
        self.assertEqual(len(list(package.parent.glob('*.zip'))), 1)
        with zipfile.ZipFile(package) as archive:
            self.assertEqual(archive.read('CLASES/README.md').decode(), '# Corrección actual')
            self.assertIn('CLASES/src/new.py', archive.namelist())

    def test_downloaded_folder_can_be_packaged_without_repository(self):
        package, metadata = empaquetado.preparar_paquete(self.project)
        destination = self.project / 'download'
        with zipfile.ZipFile(package) as archive:
            archive.extractall(destination)
        current, downloaded = empaquetado.preparar_paquete(destination / 'CLASES')
        self.assertEqual(metadata['version'], downloaded['version'])
        self.assertEqual(package.read_bytes(), current.read_bytes())

    def test_folder_must_have_its_own_publication_files(self):
        child = self.project / 'child'
        child.mkdir()
        with self.assertRaisesRegex(RuntimeError, 'publica.py y src'):
            empaquetado.preparar_paquete(child)

    def test_generated_outputs_do_not_change_content_version(self):
        package, before = empaquetado.preparar_paquete(self.project)
        self.put('pdfs/generated.pdf', b'new generated PDF')
        self.put('htmls/article.html', 'generated HTML')
        self.put('linkedin/article_linkedin.txt', 'local article')
        self.put('hashes.json', '{"new":1}')
        current, after = empaquetado.preparar_paquete(self.project)
        self.assertEqual(before, after)

    def test_change_during_packaging_preserves_existing_zip(self):
        package, before = empaquetado.preparar_paquete(self.project)
        previous = package.read_bytes()
        verifier = empaquetado.verify_package
        def mutate(path):
            result = verifier(path)
            self.put('README.md', '# Edición simultánea')
            return result
        with patch.object(empaquetado, 'verify_package', side_effect=mutate):
            with self.assertRaisesRegex(RuntimeError, 'cambió durante'):
                empaquetado.preparar_paquete(self.project)
        self.assertEqual(package.read_bytes(), previous)

    def test_change_after_zip_is_detected_before_publication(self):
        package, metadata = empaquetado.preparar_paquete(self.project)
        self.put('README.md', '# Cambio posterior')
        with self.assertRaisesRegex(RuntimeError, 'difieren del ZIP'):
            empaquetado.comprobar_version(self.project, metadata)

    def test_local_page_includes_download_author_and_same_archive(self):
        package, metadata = empaquetado.preparar_paquete(self.project)
        page = empaquetado.preparar_web(self.project, package, metadata)
        text = page.read_text(encoding='utf-8')
        self.assertIn('href="CLASES.zip"', text)
        self.assertIn('Víctor Estrada Díaz', text)
        self.assertIn(metadata['version'][:12], text)
        self.assertEqual((page.parent / 'CLASES.zip').read_bytes(), package.read_bytes())

    def test_source_links_have_exact_local_copies_from_same_zip(self):
        self.put('documentos/UNIHOLOG/ES_49_clases.md', '# Clases $U_c$\r\n')
        self.put('documentos/UNIHOLOG/manifest.json', json.dumps({'documents': [{'file': 'ES_49_clases.md'}]}))
        package, metadata = empaquetado.preparar_paquete(self.project)
        page = empaquetado.preparar_web(self.project, package, metadata)
        self.assertIn('fuentes/ES_49_clases.md', page.read_text(encoding='utf-8'))
        with zipfile.ZipFile(package) as archive:
            self.assertEqual((page.parent / 'fuentes/ES_49_clases.md').read_bytes(),
                             archive.read('CLASES/documentos/UNIHOLOG/ES_49_clases.md'))


class PublicationTests(unittest.TestCase):
    def setUp(self):
        spec = importlib.util.spec_from_file_location('clases_publica_tested', ROOT / 'publica.py')
        self.publica = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.publica)

    def test_web_upload_includes_project_zip_page_and_sources(self):
        ftp = types.ModuleType('PackPublica.FTPClient')
        ftp.FTPClient = Mock()
        web = types.ModuleType('PackPublica.WebPublisher')
        web.WebPublisher = Mock()
        self.publica.PUBLICAR_WEB = True
        with tempfile.TemporaryDirectory(dir=ROOT) as directory:
            root = Path(directory)
            (root / 'pdfs').mkdir()
            (root / 'pdfs/fuentes').mkdir(parents=True)
            package = root / 'pdfs/CLASES.zip'
            package.write_bytes(b'fixture')
            with patch.dict(sys.modules, {'PackPublica': types.ModuleType('PackPublica'),
                                        'PackPublica.FTPClient': ftp, 'PackPublica.WebPublisher': web}), \
                 patch.object(self.publica, 'PROJECT_DIR', root), \
                 patch.object(empaquetado, 'verify_package', return_value={'version': 'fixture'}), \
                 patch.object(empaquetado, 'comprobar_version'):
                self.publica.publicar_web(root / 'pdfs')
        calls = web.WebPublisher.call_args_list
        self.assertIn('.zip', calls[0].kwargs['extensions'])
        self.assertIn('.html', calls[0].kwargs['extensions'])
        self.assertTrue(any(call.kwargs['remote_dir'].endswith('/fuentes') for call in calls))
        self.assertEqual(web.WebPublisher.return_value.sync.call_count, 3)

    def test_main_generates_catalog_and_documents_before_packaging(self):
        from contextlib import ExitStack
        import linkedin
        events = []
        engine = types.ModuleType('PackPublica.publicar')
        engine.Publicar = Mock()
        with tempfile.TemporaryDirectory(dir=ROOT) as directory, ExitStack() as stack:
            root = Path(directory)
            (root / 'ES_01_example.md').write_text('Article', encoding='utf-8')
            pdfs = root / 'pdfs'
            pdfs.mkdir()
            stack.enter_context(patch.dict(sys.modules, {'PackPublica.publicar': engine}))
            stack.enter_context(patch.object(sys, 'argv', ['publica.py']))
            stack.enter_context(patch.object(self.publica, 'PROJECT_DIR', root))
            stack.enter_context(patch.object(self.publica.os, 'chdir'))
            stack.enter_context(patch.object(self.publica.shutil, 'copy2'))
            stack.enter_context(patch.object(self.publica, 'generar_catalogo_cat', side_effect=lambda x: events.append('catalog')))
            stack.enter_context(patch.object(self.publica, 'generar_derivados', side_effect=lambda x: events.append('documents')))
            stack.enter_context(patch.object(linkedin, 'generar_linkedin', side_effect=lambda *a, **kw: events.append('linkedin')))
            def package(root):
                events.append('package')
                return root / 'zenodo/CLASES.zip', {'version': 'fixture', 'files': []}
            stack.enter_context(patch.object(empaquetado, 'preparar_paquete', side_effect=package))
            stack.enter_context(patch.object(empaquetado, 'preparar_web', return_value=pdfs / 'proyecto.html'))
            stack.enter_context(patch.object(self.publica, 'asegurar_pdfs_publicables', return_value=pdfs))
            stack.enter_context(patch.object(self.publica, 'copiar_web_base_a_pdfs'))
            stack.enter_context(patch.object(self.publica, 'publicar_web'))
            self.publica.main()
        self.assertEqual(events, ['catalog', 'documents', 'linkedin', 'package'])

    def test_failed_generation_stops_publication_even_if_fallback_runs(self):
        document = Mock()
        document.fichero = Path('ES_01_example.md')
        document.generar_derivados.side_effect = [RuntimeError('PDF failed'), {}]
        with self.assertRaisesRegex(RuntimeError, 'Publicación detenida'):
            self.publica.generar_derivados([document])


if __name__ == '__main__':
    unittest.main()
