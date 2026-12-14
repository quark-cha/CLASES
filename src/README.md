# Herramientas de CLASES

Autor: Víctor Estrada Díaz. Código HL3; condiciones en https://estradad.es/licencia.php.
Python 3.10 o posterior. Solo biblioteca estándar; no requiere descargas ni acceso a red.

Desde la raíz del proyecto:

```powershell
python src/fuentes.py listar
python src/fuentes.py sincronizar
python src/fuentes.py verificar
python src/ramanujan.py --terminos 3 --precision 80
python -m unittest discover -s tests -v
```

`fuentes.py` lee únicamente los españoles actuales de `../UNIHOLOG` indicados en
`fuentes.json`. Copia sus bytes íntegros a `documentos/UNIHOLOG`, registra SHA-256
y las líneas donde aparecen clases, y no modifica ni mueve los originales.
Una copia local editada bloquea la actualización para impedir sustituciones
descontroladas. Ejecutarlo de nuevo sin cambios no reescribe archivos.

`verificar` compara también el origen cuando está disponible. En un clon aislado
de GitHub comprueba la integridad de las copias mediante el manifiesto incluido.
`--origen RUTA` permite indicar otra ubicación actual del proyecto UNIHOLOG.

`ramanujan.py` calcula sumas racionales exactas, comprueba las identidades
algebraicas del artículo y la invariancia de los productos `ab` y `ac` bajo
`(a,b,c) → (λa,b/λ,c/λ)`. La aproximación decimal a π procede de la suma truncada;
el número de dígitos de trabajo no es una certificación de exactitud de todos ellos.
No demuestra las evaluaciones elípticas de partida ni relaciones físicas nuevas.


## Empaquetado y página del proyecto

`empaquetado.py` prepara `zenodo/CLASES.zip` desde los archivos actuales.
No requiere repositorio ni herramientas de control de versiones. Incluye el
contenido local y un manifiesto con versión SHA-256 y huellas individuales.
Excluye salidas generadas, credenciales, cachés, temporales y variantes LinkedIn.
Verifica que las fuentes no cambien mientras prepara el archivo ni antes de
publicarlo. No consulta servicios externos ni accede a Zenodo.

```powershell
python publica.py --solo-zip
python publica.py --preparar-web
python publica.py --web
```

`--preparar-web` crea `pdfs/proyecto.html`, la portada y la copia web del mismo ZIP.
La copia en `pdfs/` y la de `zenodo/` son idénticas y atienden a dos destinos;
no son versiones distintas. Solo `--web` ejecuta FTP mediante PUBLICAR y verifica
los archivos remotos. Un fallo de generación impide continuar con la subida.


## LinkedIn local

`linkedin.py` crea variantes `_linkedin.txt` y una copia lista para pegar en
`linkedin/`. Ejecutar `python publica.py --linkedin`. Conserva el artículo,
convierte las fórmulas a Unicode y añade el enlace al PDF normal de la web.
`linkedin_texto.py` rechaza órdenes matemáticas sin conversión para no generar
fórmulas incompletas. Las variantes Markdown anteriores siguen siendo compatibles.
No requiere PUBLICAR para generar el TXT, no prepara paquetes y no conecta
con FTP, GitHub, Zenodo ni LinkedIn. Las ediciones propias se conservan.
