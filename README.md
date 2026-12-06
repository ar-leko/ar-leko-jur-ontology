# AR-LEKO-JUR — Ontología de Datos Abiertos

**Nombre en inglés:** Argentine Open Justice Data Ontology  
**Versión:** 1.0.1  
**Serialización:** RDF 1.1 Turtle (`.ttl`)  
**Lenguaje ontológico:** OWL 2  
**Idioma principal:** castellano (`es`)  
**Idiomas adicionales:** inglés (`en`) y portugués (`pt`)

**IRI de la ontología:** `https://w3id.org/arleko-jur`  
**IRI de esta versión:** `https://w3id.org/arleko-jur/1.0.1`  
**Perfil SHACL:** `https://w3id.org/arleko-jur/shapes/1.0.1`  
**Namespace de entidades:** `https://w3id.org/arleko-jur#`  
**Namespace de vocabularios controlados:** `https://w3id.org/arleko-jur/vocab#`  
**Autor:** ar-leko  
**Licencia:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Basado en:** [Protocolo de Implementación del Convenio Inertjurisdiccional de Datos Abiertos de Justicia versión III.pdf](<https://datos.jus.gob.ar/th/blog/protocolo-tecnico-de-datos-y-procesos-version-iii>)

> **Estado del identificador:** `https://w3id.org/arleko-jur` es el IRI estable. La negociación de contenido está escrita en `publication/w3id/ids/arleko-jur/.htaccess`, lista para copiarse a `ids/arleko-jur/` del repositorio [perma-id/w3id.org](https://github.com/perma-id/w3id.org). El archivo canónico es `docs/ontology/arlekojur.ttl`.

---

## 1. Qué es AR-LEKO-JUR

AR-LEKO-JUR es una ontología OWL 2 de ar-leko. Está basada en el protocolo indicado arriba. Cubre los datos estructurales de las instituciones de justicia, los casos del ministerio público, las causas judiciales y el envío de los archivos que alimentan el sistema estadístico.

El protocolo distingue cinco principios de diseño: anonimato, calidad a partir de datos primarios, celeridad por automatización, gradualidad entre versiones y cooperación entre instituciones. La ontología recoge ese modelo. Cada institución sigue siendo quien decide qué datos públicos comparte y conserva la tutela de los datos personales.

AR-LEKO modela normas jurídicas. AR-LEKO-JUR modela la estadística judicial abierta. Las dos ontologías pueden usarse juntas y esta versión no importa AR-LEKO. `arlekojur:Jurisdiccion` identifica a la provincia, a la Ciudad Autónoma o al ámbito nacional que envía los datos. La clase homónima de AR-LEKO clasifica el orden jurídico de una norma.

La ontología es un modelo conceptual. Las cifras, la calidad de cada envío y la interpretación procesal dependen de las instituciones firmantes y del control posterior.

## 2. Modelo conceptual

### 2.1. Clases principales

| Clase | Qué representa |
| :--- | :--- |
| `Expediente` | Superclase de caso y causa. |
| `Caso` | Investigación del ministerio público, incluida la investigación penal preparatoria. Tabla 1. |
| `Causa` | Proceso judicial. Toda causa es penal o no penal. |
| `CausaPenal` | Causa penal. Puede enlazarse con el caso de origen. Tablas 5, 5.1, 6 y 6.1. |
| `CausaNoPenal` | Causa no penal, también cuando una cámara o corte la conoce en competencia originaria. Tablas 3, 3.1, 4 y 4.1. |
| `VinculoExpediente` | Enlace por número de expediente, trámite o acumulación. No traslada la tramitación. |
| `Prejudicialidad` | Un expediente espera el pronunciamiento de otro para dictar sentencia. Cada uno sigue en su fuero. |
| `ContiendaCompetencia` | Dos o más unidades discuten quién tramita un expediente. No asigna la tramitación. |
| `Concurso` | Concurso ideal o real de dos o más imputaciones del mismo expediente. |
| `ImputacionDelito` | Delito consignado en un caso o en una causa penal. |
| `DecisionCaso` | Decisión fiscal o judicial que cambia el estado del caso o la situación de una persona. Tabla 2. |
| `ActoProcesalPenal` | Acto judicial que cambia el estado del proceso penal. Tabla 6. |
| `MovimientoProcesal` | Acto o estado de una causa no penal. Tabla 4. |
| `Audiencia` | Audiencia del proyecto de oralidad. Tabla 4.1. |
| `Recurso` | Recurso ante la alzada. `RecursoPenal` es la tabla 6.2 y `RecursoNoPenal` es la tabla 4.2. |
| `VictimaRegistrada` | Víctima identificada de un caso. Tabla 1.2. |
| `PersonaDenunciada` | Código local de una persona denunciada o imputada. Tablas 2.1 y 6.1. |
| `Parte` | Intervención en una causa no penal. `PartePersonaFisica` o `PartePersonaJuridica`. Tabla 3.1. |
| `InstitucionJusticia` | Institución productora: consejo de la magistratura, poder judicial, ministerio público fiscal o de la defensa. |
| `Jurisdiccion` | Provincia, Ciudad Autónoma de Buenos Aires o Nación. |
| `Circunscripcion` | Circunscripción, departamento o distrito judicial interno. |
| `UnidadOperativa` | Dependencia con código propio. `UnidadMinisterioPublico` y `UnidadOperativaJusticia` son especializaciones y pueden coincidir en una misma fiscalía. |
| `Delito` | Tipo delictivo. La clase equivale a los 864 códigos de `EsquemaDelito`. Un expediente combina varios y no admite otro. |
| `InformeEstructural` | Corte estructural. Lo especializan infraestructura, dotación, plaza, presupuesto, salario, mediación y proceso disciplinario. |
| `EnvioDatos` | Remisión periódica de una institución. |
| `ArchivoDatos` | CSV UTF-8 cuyo nombre codifica país, jurisdicción, organismo, tabla, mes y año. |
| `ControlCalidad` | Control automático, manual o de consistencia. |
| `Publicacion` e `Indicador` | Datos publicados y lectura agregada para la ciudadanía. |

`UnidadMinisterioPublico` y `UnidadOperativaJusticia` no se declaran disjuntas. Una fiscalía puede llevar los dos tipos. El protocolo usa `id_unidad_mp` en los ministerios públicos e `id_uosj` en los poderes judiciales para esa misma idea de dependencia.

### 2.2. Propiedades principales

**Institución y territorio**
- `perteneceAInstitucion` / `tieneUnidad`
- `enCircunscripcion` / `comprendeUnidad`
- `institucionEnJurisdiccion` / `tieneInstitucion`
- `circunscripcionDeInstitucion` / `tieneCircunscripcion`
- `tipoInstitucion`, `tipoUnidad`

**Expedientes**
- `tramitadoPor` / `tramitaCaso` enlaza el caso con la unidad del ministerio público
- `tramitadaPor` / `tramitaCausa` enlaza la causa con la unidad jurisdiccional
- `casoOrigen` / `tieneCausaJudicial` enlaza la causa penal con el caso
- `expedienteOrigen` / `expedienteVinculado` y `tipoVinculo` forman el vínculo por número, trámite o acumulación
- `expedienteSuspendido` / `expedientePrejudicial` forman la prejudicialidad
- `expedienteEnContienda` / `unidadEnContienda` forman la contienda de competencia
- `concursoEn`, `agrupaImputacion` y `tipoConcurso` registran el concurso ideal o real
- `registradaEn` / `tieneImputacion`
- `decisionEnCaso`, `actoEnCausa`, `movimientoEn`, `audienciaEn`
- `victimaDe`, `vinculadaA`, `parteEn`
- `acumulaEn` registra la acumulación: el CSV pone el identificador destino en `estado_procesal` cuando `acto_procesal` es `acumulacion`
- `tribunalAlzada` / `recibeRecurso` y `tribunalOrigen` / `remiteRecurso`

**Clasificación**
- `genero`, `materia`, `tipoVictima`, `relacionVictima`, `lugarHecho`
- `tipoDecision`, `tipoActo`, `objetoLitigio`, `rolParte`, `tipoPersonaJuridica`
- `tipoAudiencia`, `estadoAudiencia`, `tipoRecurso`, `cargo`, `tramoEdad`

**Estructura, envío y publicación**
- `deInstitucion` / `tieneInforme` y `deUnidad` / `tieneInformeUnidad`
- `contieneArchivo` / `archivoEnEnvio`
- `enviadoPor`, `tablaEnvio`, `codigoOrganismo`, `jurisdiccionArchivo`
- `controlSobre`, `publicaDatosDe`, `indicadorDe`

La circunscripción y la unidad viajan repetidas en casi todas las tablas CSV. En el grafo viven en la unidad, y el caso o la causa apuntan a esa unidad.

### 2.3. Propiedades de datos

- **Identificación:** `identificadorLocal`, `codigoAnonimo`, `codigoUnidad`, `codigoCircunscripcion`, `denominacion`, `codigoDelito`, `nombreArchivo`, `codigoPais`.
- **Fechas:** `fechaInicio`, `fechaHecho`, `horaHecho`, `fechaDecision`, `fechaActoProcesal`, `fechaConvocatoria`, `fechaRealizacion`, `fechaCorte`, `fechaEnvio`. El CSV usa `DD/MM/AAAA`; en RDF la fecha es `xsd:date`.
- **Hecho y personas:** `tentativa`, `flagrancia`, `edadAnios`, `residencia`, `cuit`, `autorNoIdentificado`.
- **Conteos del caso y de la causa no penal:** `cantidadAutoresIdentificados`, `cantidadAutoresNoIdentificados`, `cantidadMenoresIdentificados`, `cantidadActores`, `cantidadDemandados`.
- **Textos abiertos:** `descripcionActo`, `descripcionEstado`, `descripcionDecision`, `notaCalidad`.
- **Infraestructura:** latitud y longitud en grados decimales, cantidades de edificios según tenencia, superficie cubierta y computadoras.
- **Presupuesto y salario:** montos nominales en pesos. El salario de referencia es el bruto anual dividido 13, sin viáticos ni reintegros ocasionales.
- **Mediación:** conflictos mediables, mediaciones iniciadas, en trámite, con acuerdo y fracasadas, y cuatro conteos de duración en días corridos.
- **Período:** `periodoAnio`, `periodoMes`, `esHistorico`.

`campoProtocolo` conserva, cuando hay correspondencia directa, el nombre del campo CSV en minúscula y sin tildes.

## 3. Anonimato

El protocolo pide datos públicos y anónimos. La ontología sigue esa regla en las personas físicas:

- `codigoAnonimo` distingue a la persona dentro del caso o de la causa. El protocolo lo llama `item_caso` o `item_causa`.
- El valor CSV `0` significa autor no identificado. En RDF se afirma `autorNoIdentificado` y se omite el código.
- Se registran género y edad. La edad puntual va en `edadAnios`. El valor `65+` va en `tramoEdad` con el concepto `TramoEdad-65oMas`.
- Género, edad, relación y residencia de la víctima se informan cuando el tipo es persona física.
- El CUIT queda reservado a `PartePersonaJuridica`.
- La residencia de la víctima es una localidad o, en la Ciudad Autónoma, una comuna.

Las clases de persona son registros del expediente. Esta versión no las alinea con FOAF, para no tratarlas como fichas de identidad reutilizables.

Los valores `na`, `sd`, vacío y `null` del CSV no entran al grafo. El dato que no aplica o que la institución no tiene se omite. `notaCalidad` guarda la aclaración cuando la institución explica una variable que no puede informar o un dato anterior a 2017 que considera poco confiable.

## 4. Caso, causa y recursos

El protocolo usa **caso** para la investigación del ministerio público y **causa** para el proceso judicial. `Causa` equivale a la unión de `CausaPenal` y `CausaNoPenal`, y esas dos clases son disjuntas. `Parte` equivale a la unión de parte persona física y parte persona jurídica.

Los ministerios públicos informan las tablas 1, 1.1, 1.2, 2 y 2.1. Los poderes judiciales informan las tablas 3, 3.1, 4, 4.1, 4.2, 5, 5.1, 6, 6.1 y 6.2. La causa penal puede señalar el caso de origen con `casoOrigen`.

La audiencia se limita a los poderes judiciales que continúan el proyecto de oralidad. El recurso modela el proceso que nace en la alzada a partir de un recurso de origen. La causa originaria del tribunal de alzada sigue siendo una `Causa`, no un `Recurso`.

`tipoDecision` y `tipoActo` comparten el esquema de decisiones CD100–CD540. Si la institución informa una decisión todavía no codificada, el texto va en `descripcionDecision` o en `descripcionActo`, que es lo que el protocolo pide escribir en el campo del código. Nueve decisiones del listado no tienen código CD: la ontología les da un IRI propio y lo aclara en `skos:scopeNote`. Las dos agrupaciones del listado, estado del caso y situación de la persona, tampoco son códigos de carga.

## 5. Datos estructurales

| Informe | Tabla del protocolo | Qué reúne |
| :--- | :--- | :--- |
| `Infraestructura` | A | Edificios alquilados, en comodato o propios; superficie cubierta; computadoras y puestos conectados a la gestión; georreferencia de la unidad. |
| `Dotacion` | B.1 | Cantidades por cargo, género y materia penal o no penal. Distingue cargo real, cargo legal y la columna de vacantes del consejo. |
| `PlazaFuncional` | B.2 | Titulares y vacantes de la magistratura, con o sin subrogante, y de cada categoría de funcionarios. |
| `ProcesoDisciplinario` | B.3 | La versión III anuncia la tabla y no define variables. La clase no exige propiedades propias. |
| `Presupuesto` | C.1 | Recursos y erogaciones nominales en pesos. |
| `SalarioReferencia` | C.2 | Salario mensual bruto medio por clase de cargo. |
| `InformeMediacion` | D | Mediación o conciliación de ministerios públicos y servicios auxiliares, fuera del proceso judicial. Si coexisten las dos figuras, se informan por separado. |

Los ministerios públicos fiscales informan estos cortes en forma semestral y los poderes judiciales en forma anual. El primer corte pedido por el protocolo es el 31 de diciembre de 2016.

## 6. Vocabularios controlados

La ontología usa SKOS. Los esquemas de homologación traen la notación del protocolo cuando el documento la asigna:

- Tipos de institución y códigos de organismo del nombre de archivo (`MPF`, `MPD`, `MPT`, `STJ`, `TSJ`, `MPC`, `CSJ`).
- Género (`M`, `V`, `T` y la preferencia de no responder, prevista para la víctima).
- Materias estructurales, materias no penales (`CP`, `CO`, `CQ`, `CA`, `TF`, `FC`, `FP`, `FS`, `FV`, `PZ`, `A`, `LA`) y materias de ejemplo de la mediación.
- Tipos de víctima, relación con la persona denunciada y lugares del hecho enumerados por el protocolo.
- Decisiones y actos `CD100`–`CD540`, más las descripciones del listado que no tienen código.
- Objetos de litigio `P`, `P01`–`P20`, `F`, `F01`–`F10`, `L` y `L01`–`L12`.
- Roles de la parte, tipos de persona jurídica, audiencias, recursos no penales (`RC01`–`RC99`) y recursos penales (`RP1.1`–`RP2.1`).
- Cargos, condición de la dotación, situación de la plaza y categorías de ejemplo de funcionarios.
- Periodicidad, controles de calidad, formato CSV, tramo de edad y tablas `tabla1`–`tabla6.2`.
- Jurisdicciones. Cada provincia y la Ciudad Autónoma llevan el código de dos dígitos de la AFIP, el que el protocolo escribe en el nombre de archivo, y el código ISO 3166-2:AR. Las notaciones están tipadas (`CodigoProvinciaAfip` e `CodigoIso3166-2`) para que los dos sistemas no se confundan. El código 15 no está asignado. La Nación no tiene código de dos dígitos. El ejemplo `ARG-09-MPF` sigue siendo Salta, que además es `AR-A`. La tabla de jurisdicción sede 901 a 924 no se usa.
- Delitos. `EsquemaDelito` reproduce el nomenclador del Código Penal y de las leyes especiales, con corte del 11 de octubre de 2019: 864 códigos. Cada código es concepto SKOS e individuo de `Delito`, y `Delito` equivale exactamente a esos individuos. La jerarquía XKOS tiene cuatro niveles: rama, capítulo, tipo y subtipo. El subtipo es un código que cuelga de otro código; si el nomenclador anida más de un corte, esos códigos comparten el cuarto nivel. Una imputación señala uno, sea tipo o subtipo. En el mismo expediente el delito no se repite: una persona puede cometer varios, y varias personas pueden cometer el mismo. Dos o más imputaciones del mismo expediente pueden formar un `Concurso` ideal (art. 54 del Código Penal) o real (art. 55). `anotacion` agrega texto a ese delito, por ejemplo la tentativa, sin crear un tipo distinto. Las ramas y los capítulos no se eligen como delito. Cuatro códigos del artículo 128 llevan el sufijo oficial `/1`, escrito con guion en el IRI: son el texto vigente desde el 23 de abril de 2018 (Ley 27.436) y conviven con la fila dada de baja el día anterior. El archivo oficial escribe `CP.190.2.00.02.08` entre dos códigos del artículo 189 bis; la notación conserva ese número y el concepto cuelga de 189 bis. No se declaran equivalencias con la clasificación ICCS de UNODC.
- Fueros. `EsquemaFuero` tiene trece competencias: penal y las doce materias no penales de la tabla 3. La unidad declara los fueros que tramita. El fuero penal solo admite los 864 delitos. Cada materia no penal solo admite los objetos de litigio de su grupo. Civil patrimonial, comercial y paz comparten el grupo que el protocolo titula «patrimoniales y comerciales», porque ese listado no los separa. Las sucesiones siguen codificadas como P11 y P12, bajo ese encabezado, y las tramita la materia Familia — sucesiones. Una empresa incluida en el acervo no traslada el conflicto societario a la sucesión: ese conflicto es otra causa y puede relacionarse por vínculo o por prejudicialidad. Concursos, quiebras, ejecución fiscal, expropiación, familia, amparo y trabajo tampoco se heredan por colgar de P o de F.
- Vínculos. `VinculoExpediente` relaciona dos expedientes del mismo fuero u organismo, o de fueros y organismos distintos, por número de expediente, por trámite o por acumulación. El vínculo no cambia la unidad que tramita cada uno: una causa penal puede citar una causa civil y sigue tramitada por el fuero penal. `Prejudicialidad` es otra relación: un expediente espera el pronunciamiento del otro para dictar sentencia, y el artículo 1775 del Código Civil y Comercial suspende esa sentencia civil hasta el fin del proceso penal, con las excepciones del artículo. `ContiendaCompetencia` registra que dos o más unidades discuten quién tramita, sin elegir a la que queda a cargo.

Los esquemas de lugar del hecho, estado de audiencia, tipo de unidad y categoría de funcionario reproducen los ejemplos del protocolo. Una institución puede ampliarlos con conceptos nuevos del mismo esquema. El objeto de litigio y la decisión siguen siendo listas de homologación: un valor nuevo se describe en el campo y puede incorporarse después como concepto.

## 7. Envío y publicación

El nombre de archivo tiene la forma `ARG-09-MPF-tabla1-01-2017`: país ISO 3166-1 alfa-3, jurisdicción, organismo, tabla, mes y año del contenido. Un archivo histórico antepone `h` a la tabla y usa como fecha el corte, como en `ARG-09-MPF-h-tabla1-12-2016`.

`ArchivoDatos` registra ese nombre y sus partes. `EnvioDatos` agrupa los archivos de una remisión. Los datos primarios del mes anterior se generan entre el día 1 y el día 10. `ControlCalidad` distingue el control automático, el manual y el de consistencia. `Publicacion` pide al menos un formato abierto; `Formato-CSV` documenta el CSV UTF-8 con encabezado.

El protocolo describe además el depósito de los archivos y el uso de clientes de transferencia. Esas instrucciones operativas, incluido cualquier usuario de ejemplo, quedan fuera de la ontología.

## 8. Alineación con estándares externos

AR-LEKO-JUR reutiliza IRIs canónicos mediante `rdfs:subClassOf` y `rdfs:subPropertyOf`. No declara `owl:imports`. El nodo de la ontología lo dice en `rdfs:comment` y los señala con `rdfs:seeAlso`. `dcterms:conformsTo` apunta al perfil SHACL `https://w3id.org/arleko-jur/shapes/1.0.1`.

- **OWL 2** es el lenguaje de la ontología. [OWL 2 Overview](https://www.w3.org/TR/owl2-overview/).
- **RDF 1.1 Turtle** es la serialización.
- **SHACL** valida la lista cerrada, la pareja expediente-delito, los códigos de provincia, los IRIs y las claves de cada tabla. [SHACL](https://www.w3.org/TR/shacl/). El perfil es `shapes/arlekojur-shapes.ttl`.
- **SKOS** para los vocabularios. [SKOS](https://www.w3.org/2004/02/skos/core).
- **XKOS:** `EsquemaDelito` ordena rama, capítulo, tipo y subtipo con `xkos:levels`. [XKOS](http://rdf-vocabulary.ddialliance.org/xkos).
- **ORG:** `InstitucionJusticia` y `UnidadOperativa` son `org:Organization`. [Organization Ontology](https://www.w3.org/TR/vocab-org/).
- **DCAT:** `ArchivoDatos` es `dcat:Distribution` y `Publicacion` es `dcat:Dataset`. [DCAT](https://www.w3.org/TR/vocab-dcat/).
- **PROV:** `EnvioDatos` es `prov:Activity` y `ArchivoDatos` es `prov:Entity`. [PROV-O](https://www.w3.org/TR/prov-o/).
- **WGS84 Geo:** `latitud` y `longitud` especializan `geo:lat` y `geo:long`.
- **Dublin Core Terms** y **VANN** anotan la ontología.
- **XSD** tipa fechas, booleanos, enteros y cadenas.
- **ISO 3166-1 alfa-3** fija el país del nombre de archivo (`ARG`). **ISO 3166-2:AR** da la notación provincial, además del código AFIP de dos dígitos. [Registro ISO 3166-2:AR](https://www.iso.org/obp/ui/#iso:code:3166:AR).
- **ICCS (UNODC):** `EsquemaDelito` remite a la Clasificación Internacional de Delitos con Fines Estadísticos. Esa remisión no afirma `skos:exactMatch` ni `skos:closeMatch`.
- **AR-LEKO:** cada ley citada es una `arleko:Norma` en `alignments/arlekojur-alignments.ttl`. El Código Penal, el Código Civil y Comercial y las leyes especiales del nomenclador llevan tipo y número de norma. Las clases de jurisdicción no se declaran equivalentes: la de esta ontología identifica a quien envía los datos.
- **AR-LEKO-PER:** la persona denunciada y la parte persona física son `arper:NaturalPerson`. La parte persona jurídica es `arper:LegalPerson`. La víctima y la parte, que pueden ser de uno u otro tipo, son `arper:Person`. El género remite a `person:genderIdentity` y el CUIT de la persona jurídica remite a `fiscal:CUIT`. El registro estadístico no trae nombre, documento ni domicilio de la persona física.
- **CC BY 4.0** es la licencia.

Quien necesite los axiomas de SKOS, XKOS, ORG, Geo, PROV o DCAT tiene que cargarlos aparte.

## 9. Identificadores y versionado

- IRI de la ontología: `https://w3id.org/arleko-jur`
- IRI de versión: `https://w3id.org/arleko-jur/1.0.1`
- Perfil SHACL: `https://w3id.org/arleko-jur/shapes/1.0.1`
- Términos: `https://w3id.org/arleko-jur#`
- Vocabularios: `https://w3id.org/arleko-jur/vocab#`
- Prefijo de términos: `arlekojur`
- Prefijo de vocabularios: `ajv`

La versión publicada es la 1.0.1. El archivo canónico es `docs/ontology/arlekojur.ttl`, con las mismas tripletas en JSON-LD, RDF/XML y N-Triples. La copia de esta versión es `docs/1.0.1/arlekojur.ttl`. La copia de trabajo para las pruebas es `ontology/arlekojur-1.0.1.ttl`. Los conceptos controlados están definidos en el mismo documento.

La redirección sigue el mismo alojamiento que AR-LEKO. Un cliente con `Accept: text/turtle`, `application/ld+json`, `application/rdf+xml` o `application/n-triples` recibe esa serialización desde jsDelivr. Cualquier otro cliente, incluido un navegador, recibe el HTML de GitHub Pages.

| IRI | RDF | HTML |
| :--- | :--- | :--- |
| `https://w3id.org/arleko-jur` | `docs/ontology/arlekojur.*` en `main` | `https://ar-leko.github.io/ar-leko-jur-ontology/` |
| `https://w3id.org/arleko-jur/vocab` | el mismo documento | la misma página |
| `https://w3id.org/arleko-jur/1.0.1` | `docs/1.0.1/arlekojur.*` en la etiqueta `1.0.1` | `https://ar-leko.github.io/ar-leko-jur-ontology/1.0.1/` |
| `https://w3id.org/arleko-jur/shapes/1.0.1` | `shapes/arlekojur-shapes.ttl` en la etiqueta `1.0.1` | el archivo en GitHub |
| `https://w3id.org/arleko-jur/alignments` | `docs/alignments/arlekojur-alignments.ttl` en `main` | `https://ar-leko.github.io/ar-leko-jur-ontology/alignments/` |
| `https://w3id.org/arleko-jur/alignments/1.0.1` | el mismo archivo en la etiqueta `1.0.1` | la misma página |

w3id.org solo redirige: el contenido tiene que estar publicado antes del pull request. El repositorio público es `https://github.com/ar-leko/ar-leko-jur-ontology`, la rama `main` publica GitHub Pages desde la carpeta `docs/`, y la etiqueta `1.0.1` fija la versión y el perfil SHACL. El directorio `publication/w3id/ids/arleko-jur/` se copia tal cual a `ids/arleko-jur/` de [perma-id/w3id.org](https://github.com/perma-id/w3id.org). El nombre `arleko-jur` está libre. La administración queda en la cuenta `ar-leko`, igual que `https://w3id.org/arleko`.

Para catálogos, buscadores y agentes, el autor `ar-leko` y las materias están en el Turtle (`dcterms:creator`, `dcterms:subject`, `dcat:keyword`) y en el JSON-LD de `docs/index.html`. `docs/sitemap.xml` y `docs/robots.txt` orientan a los buscadores. `docs/llms.txt` resume el modelo para un agente.

## 10. Ejemplo de datos

El ejemplo es ilustrativo. No corresponde a un caso real ni afirma un estado procesal.

```turtle
@prefix arlekojur: <https://w3id.org/arleko-jur#> .
@prefix ajv: <https://w3id.org/arleko-jur/vocab#> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .

<https://data.example.org/institucion/mpf>
    a arlekojur:InstitucionJusticia ;
    arlekojur:tipoInstitucion ajv:TipoInstitucion-MinisterioPublicoFiscal ;
    arlekojur:institucionEnJurisdiccion <https://data.example.org/jurisdiccion/ejemplo> .

<https://data.example.org/unidad/fiscalia-1>
    a arlekojur:UnidadMinisterioPublico ;
    arlekojur:perteneceAInstitucion <https://data.example.org/institucion/mpf> ;
    arlekojur:codigoUnidad "1" ;
    arlekojur:fuero ajv:Fuero-Penal .

<https://data.example.org/caso/ipp-100>
    a arlekojur:Caso ;
    arlekojur:identificadorLocal "IPP-100" ;
    arlekojur:tramitadoPor <https://data.example.org/unidad/fiscalia-1> ;
    arlekojur:fechaInicio "2017-03-01"^^xsd:date ;
    arlekojur:cantidadAutoresIdentificados 1 .

<https://data.example.org/caso/ipp-100/persona/1>
    a arlekojur:PersonaDenunciada ;
    arlekojur:vinculadaA <https://data.example.org/caso/ipp-100> ;
    arlekojur:codigoAnonimo "persona1" ;
    arlekojur:genero ajv:Genero-Mujer ;
    arlekojur:tramoEdad ajv:TramoEdad-65oMas .

<https://data.example.org/caso/ipp-100/delito/1>
    a arlekojur:ImputacionDelito ;
    arlekojur:registradaEn <https://data.example.org/caso/ipp-100> ;
    arlekojur:delito ajv:Delito-CP.079.0.00.00.00 ;
    arlekojur:anotacion "Hecho en la vía pública." .

<https://data.example.org/caso/ipp-100/delito/2>
    a arlekojur:ImputacionDelito ;
    arlekojur:registradaEn <https://data.example.org/caso/ipp-100> ;
    arlekojur:delito ajv:Delito-CP.080.0.00.00.00 .

<https://data.example.org/caso/ipp-100/concurso>
    a arlekojur:Concurso ;
    arlekojur:concursoEn <https://data.example.org/caso/ipp-100> ;
    arlekojur:tipoConcurso ajv:Concurso-Real ;
    arlekojur:agrupaImputacion <https://data.example.org/caso/ipp-100/delito/1> , <https://data.example.org/caso/ipp-100/delito/2> .
```

En un conjunto de producción, los IRI de las instancias tienen que seguir una política estable dentro de cada institución y conservar la procedencia del envío.

## 11. Validación

El Turtle se parseó con RDFLib 7.6.0. El grafo contiene **18.253 tripletas, 45 clases, 96 propiedades de objeto, 75 propiedades de datos, 1 propiedad de anotación, 3 tipos de datos, 33 esquemas SKOS y 1.265 conceptos**. Cada clase, propiedad y tipo de datos tiene etiqueta en castellano, inglés y portugués. Cada esquema y cada concepto tiene `skos:prefLabel` en los tres idiomas.

`shapes/arlekojur-shapes.ttl` es el perfil SHACL 1.0.1. La imputación queda cerrada: admite el expediente, un delito de la lista, la anotación, la tentativa y la flagrancia. `codigoDelito` no se escribe en el expediente; en el individuo `Delito` tiene que ser una de las 864 cadenas. Un expediente no repite un delito. Cada provincia lleva un código AFIP de dos dígitos y un código ISO 3166-2:AR. Toda propiedad de objeto apunta a un IRI. Las tablas 1, 1.1, 1.2, 2, 2.1, 3, 3.1, 4, 4.1, 4.2, 5, 5.1, 6, 6.1 y 6.2 exigen la clave de la fila. Fecha, conteos, género y edad siguen siendo opcionales. El perfil también rechaza un delito cometido que no fue imputado, una causa penal en un tribunal sin fuero penal y un objeto de litigio ajeno al fuero de la materia. Acepta varios delitos distintos en el mismo caso, un concurso real o ideal, una prejudicialidad entre fueros y una unidad con más de un fuero. Rechaza un concurso de una sola imputación, un concurso que mezcla expedientes, una prejudicialidad de un expediente consigo mismo y una contienda con una sola unidad.

Para repetir el parseo:

```bash
python3 -m venv .venv
.venv/bin/pip install rdflib
.venv/bin/python -c "from rdflib import Graph; g=Graph(); g.parse('docs/ontology/arlekojur.ttl'); print(len(g))"
```

## 12. Límites del modelo y trabajo futuro

- El nomenclador de delitos es el corte del 11 de octubre de 2019 y es la lista cerrada de `Delito`. No incluye reformas posteriores ni una correspondencia con ICCS.
- La tabla B.3 se anuncia sin variables.
- La versión III deja en blanco el código de archivo de las tablas estructurales. `EsquemaTablaEnvio` cubre las tablas primarias `tabla1` a `tabla6.2`.
- Los efectos de una decisión, de una acumulación o de un recurso dependen del derecho local. La ontología registra la clasificación y el vínculo.
- `materia` apunta a conceptos de tres esquemas distintos según el registro. En la causa no penal el perfil exige materia y objeto, y la forma del fuero comprueba que coincidan con la unidad.
- Falta una comprobación de consistencia OWL 2 DL y la coherencia entre `edadAnios` y `tramoEdad`.
- `owl:oneOf` de los 864 delitos permanece en este archivo. Separarlo e importarlo no alivia a un razonador que siga `owl:imports`. Cada individuo está tipado como `Delito`. `owl:oneOf` ya los declara distintos.
- No hay `owl:hasKey`. El código de una unidad se repite entre instituciones, y `codigoDelito` es la notación del individuo del nomenclador. SHACL cierra la lista y evita repetir un delito en el expediente. `notaCalidad` no tiene dominio: se anota en el registro que corresponda.
- Un término que una versión futura retire se marcará con `owl:deprecated true` y un comentario del reemplazo. Esta versión no retira términos.

---

## English summary

**AR-LEKO-JUR (Argentine Open Justice Data Ontology), version 1.0.1**, by ar-leko, is an OWL 2 ontology serialized in RDF 1.1 Turtle. It is based on `Protocolo de Implementación del Convenio Inertjurisdiccional de Datos Abiertos de Justicia versión III-1.pdf`. It models justice institutions, structural statistics, public-prosecution cases, court proceedings, appeals and file submission. The offence class is exactly the official nomenclature of 11 October 2019, arranged in four XKOS levels: branch, chapter, offence and subtype. One person may commit several of those offences, and the same offence is not repeated in one proceeding. Two or more imputations in the same proceeding may form an ideal or a real concurrence. A criminal court hears only those offences. Each non-criminal subject matter hears only the litigation subjects the protocol groups under it. Successions stay coded as P11 and P12 and are heard by the family-successions matter. Proceedings may be linked by case-file number, proceeding step or joinder, may wait on one another before judgment, or may be the subject of a dispute over which court hears them. None of those relations moves the hearing. Spanish is the primary language, with English and Portuguese labels.

Personal data stay out of the model. A natural person is an anonymous local code plus gender and age. The CSV sentinels `na`, `sd` and null are omitted rather than stored. Repeated district and unit keys are normalized onto the operational unit. Prosecution **cases** and judicial **proceedings** (`causa`) are disjoint branches, and every proceeding is either criminal or non-criminal.

The Turtle file was parsed with RDFLib. The graph contains **18,253 triples, 45 classes, 96 object properties, 75 datatype properties, 1 annotation property, 3 datatypes, 33 SKOS schemes and 1,265 concepts**. Alignments to OWL 2, SHACL, SKOS, XKOS, ORG, WGS84 Geo, PROV, DCAT and ISO 3166-2 use canonical IRIs and do not import those ontologies. The offence scheme points to the UNODC ICCS and does not assert a concept-level match. The ontology declares `dcterms:conformsTo <https://w3id.org/arleko-jur/shapes/1.0.1>`. That SHACL profile closes an offence imputation, keeps `codigoDelito` on the catalogue individual, rejects a repeated offence in the same proceeding, checks the two-digit AFIP code and the ISO 3166-2:AR code, requires IRIs on object properties, and requires the key of each protocol table. It also rejects a litigation subject outside the court's subject-matter jurisdiction, a proceeding linked to itself, a concurrence across two proceedings, and a jurisdictional dispute with a single court. `https://w3id.org/arleko-jur` is the stable vocabulary IRI. Content negotiation is defined in `publication/w3id/ids/arleko-jur/.htaccess`: browsers are sent to GitHub Pages and RDF clients to jsDelivr. The rules are copied to `ids/arleko-jur/` in perma-id/w3id.org. The public repository is `ar-leko/ar-leko-jur-ontology`.

**Outstanding work:** an OWL 2 DL consistency check; the coherence between age in years and the age band; an explicit alignment of the 2019 offence nomenclature with the UNODC ICCS; and the variables of disciplinary table B.3, which the protocol names without defining them.
