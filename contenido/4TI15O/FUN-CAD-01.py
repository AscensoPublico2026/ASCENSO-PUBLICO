# -*- coding: utf-8 -*-
"""Día 15 · Cadena de custodia y manejo de EMP y EF — 4TI-15."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _lib import secciones_mapeadas, aplicar_todas, limpieza_rol, modulos, armar

META = dict(
    codigo='FUN-CAD-4TI15O-01',
    archivo='FUN-CAD-4TI15O-01-cadena-custodia-emp-ef.html',
    dia=17,
    dias=23,
    titulo_doc='Cadena de custodia y manejo de EMP y EF',
    h1='Cadena de custodia<br>y manejo de EMP y EF',
    kicker='Día 17 · Conocimientos específicos',
    sub='El procedimiento operativo que hace que lo recaudado <strong>sirva</strong>. La <strong>diligencia</strong> y su acta, la <strong>organización y logística</strong> de una actuación, el <strong>inventario paso a paso</strong>, la <strong>cadena de custodia</strong> con sus eslabones y responsables, el tratamiento de <strong>discrepancias y novedades</strong>, el <strong>registro fotográfico</strong>, la <strong>trazabilidad documental</strong> del expediente y los <strong>reportes</strong>. Es el día más práctico del curso: aquí no se discute qué dice la norma, sino cómo se cumple con las manos.',
    badges=['⏱ 110-130 min', '📦 EMP y EF', '🔗 Custodia'],
    fmeta='Cadena de custodia y manejo de elementos materiales probatorios y evidencia física',
    cargo='Técnico Investigador 4TI-15 (Nivel Técnico)',
    conv='257-2026',
    alerta='Cadena de custodia y manejo de EMP y EF',
)

FUENTE = 'guias/FUN-AII-01-diligencias-inventarios-medidas-cautelares.html'
SEC = secciones_mapeadas(FUENTE)

# ---------------------------------------------------------------------------
# La base es una guía de control ADUANERO. Los reemplazos de identidad no
# bastan para tres de sus módulos: el del rol (traía «código 202, grado 02» y
# el «subproceso de fiscalización y liquidación»), el de verificaciones (traía
# una tabla con filas «Aduanera» y «Cambiaria», el RUT y un ejemplo sobre 20
# estibas contra una declaración de importación) y el de cadena de custodia
# (estaba escrito sobre bodegas y depositarios aduaneros). Además fundaba la
# reserva disciplinaria en el «Estatuto Tributario, art. 583» y afirmaba que el
# Decreto 1165 de 2019 era el «régimen disciplinario vigente», que es falso:
# es el régimen de aduanas. Esos tres módulos se reescriben completos; los
# demás se reencuadran con reemplazos.
# ---------------------------------------------------------------------------

CAB_NUEVA = '''  <span class="eyebrow">Sección 3 · Desarrollo</span>
  <h2 class="sec-title">📖 Diligencias, aseguramiento, inventario, cadena de custodia y gestión documental</h2>
  <p>Esta sección es la más extensa. Recorre las funciones de su ficha como si trabajara un caso real, con teoría, normas, ejemplos, ejercicios y puntos de control. El hilo conductor es la <mark>diligencia en la dependencia de Yumbo</mark> que le presentamos al inicio. No memorice: entienda el criterio, porque las preguntas cambian los nombres y los datos, pero el criterio es siempre el mismo.</p>

  <div class="mmap-t">🧠 Mapa del caso completo</div>
  <div class="mmap">
    <div class="node"><span class="ic">📝</span><h5>1. Diligencia</h5><p>Comisión, logística y acta</p></div>
    <div class="arrow">➜</div>
    <div class="node"><span class="ic">🔒</span><h5>2. Aseguramiento</h5><p>Identificación y rótulo</p></div>
    <div class="arrow">➜</div>
    <div class="node"><span class="ic">📦</span><h5>3. Inventario</h5><p>Conteo, descripción y precinto</p></div>
    <div class="arrow">➜</div>
    <div class="node"><span class="ic">🔗</span><h5>4. Custodia</h5><p>Eslabones y registro</p></div>
    <div class="arrow">➜</div>
    <div class="node"><span class="ic">🗂️</span><h5>5. Expediente</h5><p>Trazabilidad y reserva</p></div>
    <div class="arrow">➜</div>
    <div class="node"><span class="ic">📄</span><h5>6. Informe</h5><p>Hechos verificados, sin calificar</p></div>
  </div>

  <div class="modulo">
    <div class="modulo-head"><span class="modulo-n">1</span>'''

# --------------------------------------------------------------- módulo nuevo 1
EMP_MOD = '''<h3>EMP y EF: qué es cada cosa y por qué la custodia existe</h3></div>
    <div class="b-texto">
      <p>Antes del procedimiento conviene fijar el vocabulario, porque la prueba escrita lo usa con precisión y porque de él depende entender qué se custodia y para qué.</p>
      <div class="tabla-wrap">
        <table>
          <thead><tr><th>Concepto</th><th>Qué es</th><th>Ejemplo en una actuación disciplinaria</th></tr></thead>
          <tbody>
            <tr><td><strong>EMP</strong><br>Elemento material probatorio</td><td>Objeto, documento o registro que, por sí mismo o analizado, permite establecer un hecho relevante para la actuación.</td><td>Un expediente físico, un disco duro, un registro de ingreso, un equipo, una muestra.</td></tr>
            <tr><td><strong>EF</strong><br>Evidencia física</td><td>Lo hallado y recolectado en el lugar de los hechos que se vincula a ellos y requiere un tratamiento técnico para no alterarse.</td><td>Un documento hallado en el sitio, un dispositivo encontrado conectado, restos o rastros materiales.</td></tr>
            <tr><td><strong>Cadena de custodia</strong></td><td>El conjunto de procedimientos que garantiza la <mark>autenticidad, identidad e integridad</mark> del elemento desde su recolección hasta su valoración.</td><td>El registro continuo de quién lo tuvo, cuándo, en qué estado y qué se le hizo.</td></tr>
            <tr><td><strong>Rótulo</strong></td><td>La identificación física que acompaña al elemento y lo individualiza sin lugar a confusión.</td><td>Número único, fecha y hora, quién recolectó, dónde, descripción breve.</td></tr>
            <tr><td><strong>Registro de custodia</strong></td><td>El documento donde consta cada traspaso del elemento, eslabón por eslabón.</td><td>Entrega al laboratorio, devolución, entrega a la dependencia que lo custodia.</td></tr>
          </tbody>
        </table>
      </div>
      <h4>Las tres garantías que la custodia protege</h4>
      <div class="flujo">
        <div class="flujo-paso"><div class="fp-n">1</div><div><b>Autenticidad</b><p>Que el elemento es lo que se dice que es y proviene de donde se dice que proviene. Lo acredita el registro del origen.</p></div></div>
        <div class="flujo-paso"><div class="fp-n">2</div><div><b>Identidad</b><p>Que el elemento valorado es <strong>exactamente el mismo</strong> que se recolectó, sin sustitución. Lo acredita el rótulo único y continuo.</p></div></div>
        <div class="flujo-paso"><div class="fp-n">3</div><div><b>Integridad</b><p>Que no se alteró ni se contaminó entre la recolección y la valoración. Lo acreditan el embalaje, las condiciones de almacenamiento y el registro de cada manipulación.</p></div></div>
      </div>
      <h4>Por qué esto es de su exclusiva responsabilidad</h4>
      <p>Hay una asimetría que conviene tener muy presente: quien decide el caso <strong>no estuvo en la diligencia</strong>. No vio el elemento en su contexto, no observó el estado en que se encontraba, no sabe quién estaba presente ni qué ocurrió mientras se recolectaba. Todo lo que esa persona podrá saber es lo que usted documentó. Por eso la cadena de custodia no es un trámite administrativo que acompaña al trabajo técnico: <mark>es la parte del trabajo técnico que permite que lo demás tenga valor</mark>.</p>
      <p>Y el precio de fallar está escrito: el <strong>artículo 158 del Código General Disciplinario</strong> dispone que la prueba recaudada sin las formalidades sustanciales o desconociendo derechos fundamentales <strong>se tendrá como inexistente</strong>. Un elemento sin rótulo, un eslabón sin registro, un embalaje abierto sin constancia: cada uno de esos descuidos es una vía directa a que el trabajo de un día desaparezca del expediente.</p>
      <div class="ojo"><b>👁️ Ojo en la prueba</b><p>Una ruptura de la cadena <strong>no siempre</strong> conduce a excluir el elemento: lo que hace es trasladar la discusión a si puede acreditarse por otros medios que es el mismo y que no se alteró. Por eso las opciones extremas —«la prueba se excluye automáticamente» o «la ruptura es irrelevante si el elemento es el correcto»— suelen ser las incorrectas. Lo que siempre corresponde es <strong>documentar la ruptura y ponerla en conocimiento del competente</strong>.</p></div>
    </div>
    <div class="checkpoint">
      <div class="cp-tag">✋ Punto de control</div>
      <p class="cp-q">¿Qué garantiza exactamente la cadena de custodia?</p>
      <div class="cp-opts">
        <div class="cp-op" data-ok="0" data-exp="La custodia no acredita el hecho investigado: acredita que el elemento con el que se va a trabajar es el que se recolectó y está íntegro. Lo que el hecho acredite es cuestión de valoración, y la valoración es del competente.">Que el elemento recolectado acredita el hecho que se investiga en la actuación disciplinaria.</div>
        <div class="cp-op" data-ok="1" data-exp="Correcto: autenticidad (es lo que se dice que es), identidad (es el mismo que se recolectó) e integridad (no se alteró).">La autenticidad, la identidad y la integridad del elemento: que es lo que se dice, que es el mismo que se recolectó y que no se alteró.</div>
        <div class="cp-op" data-ok="0" data-exp="La delegación de funciones de policía judicial habilita a practicar la diligencia; es distinta de la cadena de custodia, que es lo que garantiza el elemento una vez recolectado.">Que el elemento fue recolectado por un servidor con funciones de policía judicial debidamente delegadas.</div>
      </div>
      <div class="cp-fb"></div>
    </div>
  </div>

  <div class="modulo">
    <div class="modulo-head"><span class="modulo-n">2</span>'''

# --------------------------------------------------- módulo 1 de la base, nuevo
MOD_ROL = '''<h3>Su cargo en la actuación: qué hace, qué no decide y por qué eso importa</h3></div>
    <div class="def-panel"><span class="def-label">Definición</span>
      <p>El <mark>Técnico Investigador</mark> (empleo 4TI-15, nivel técnico, Convocatoria 257-2026) es el servidor que ejecuta las <strong>actividades técnicas y administrativas de apoyo</strong> a la investigación disciplinaria: acompaña diligencias, organiza la logística, identifica, rotula e inventaría elementos materiales probatorios, mantiene la cadena de custodia y sostiene la trazabilidad documental del expediente. <strong>Apoya la decisión; no la toma.</strong></p>
    </div>
    <div class="b-texto">
      <p>Para entender esta guía conviene partir del propósito del empleo: <strong>ejecutar actividades técnicas de apoyo a la función disciplinaria y a las funciones de policía judicial de la entidad</strong>, de modo que los hechos lleguen al expediente de manera verificable. Usted no califica la falta, no decreta pruebas, no decide el fondo ni impone sanciones. Lo que usted produce es un insumo: un elemento identificado, un inventario fiel, un registro de custodia continuo y un informe que dice qué observó y con qué soporte.</p>

      <h4>El marco normativo de este día</h4>
      <p>Conviene tenerlo claro desde el principio, porque la prueba escrita cita artículos y porque cada regla de este día sale de alguno de ellos:</p>
      <div class="tabla-wrap">
        <table>
          <thead><tr><th>Norma</th><th>Qué aporta a su trabajo</th></tr></thead>
          <tbody>
            <tr><td><strong>Constitución Política</strong><br>arts. 6, 15, 28, 29 y 209</td><td>El servidor responde por infringir la Constitución y la ley y por omisión o extralimitación (art. 6); la intimidad y el habeas data (art. 15); la libertad personal (art. 28); el <strong>debido proceso y la nulidad de pleno derecho de la prueba obtenida con su violación</strong> (art. 29); los principios de la función administrativa (art. 209).</td></tr>
            <tr><td><strong>Ley 1952 de 2019</strong><br>Título VI, arts. 147 a 158</td><td>Necesidad y carga de la prueba (147), imparcialidad en su búsqueda (148), medios de prueba (149), libertad probatoria (150), petición y negación de pruebas (151), <strong>comisión</strong> (152), traslado de pruebas (154), <strong>funciones de policía judicial del funcionario competente</strong> (155), <strong>colaboración técnica gratuita de cualquier organismo del Estado</strong> (156), contradicción (157) e <strong>inexistencia de la prueba</strong> (158).</td></tr>
            <tr><td><strong>Ley 1952 de 2019</strong><br>arts. 115 y 116</td><td>La <strong>reserva de la actuación disciplinaria</strong> hasta la citación a audiencia y el pliego de cargos, o hasta el archivo definitivo (115); los requisitos formales de la actuación y la regla de que, <strong>cuando la PGN ejerce funciones de policía judicial, se aplica la Ley 600 de 2000</strong> en cuanto no se oponga al código (116).</td></tr>
            <tr><td><strong>Ley 906 de 2004</strong><br>arts. 200 a 216 y 254 a 266</td><td>Quiénes ejercen policía judicial y con qué facultades; la actividad de policía judicial en la indagación e investigación y el <strong>informe ejecutivo</strong> (205); la <strong>entrevista</strong> (206); y el <strong>sistema de cadena de custodia</strong> con sus responsables y registros (254 a 266), que es la fuente de las reglas técnicas que se aplican en la práctica.</td></tr>
            <tr><td><strong>Decreto Ley 262 de 2000</strong><br>art. 10</td><td>La <strong>Dirección Nacional de Investigaciones Especiales</strong>, adscrita al Despacho del Procurador General: adelanta las investigaciones que este le asigna (num. 1), presta <strong>asesoría y colaboración técnico-científica</strong> a las dependencias de la PGN y a los demás órganos del Ministerio Público (num. 3), y <strong>ejerce funciones de policía judicial</strong> y participa en comisiones conjuntas <strong>previa designación del Procurador General</strong> (num. 6).</td></tr>
          </tbody>
        </table>
      </div>
      <div class="ojo"><b>👁️ Ojo en la prueba</b><p>Dos precisiones que la prueba suele castigar. La primera: el régimen disciplinario vigente es la <strong>Ley 1952 de 2019, modificada por la Ley 2094 de 2021</strong>, en vigencia plena desde el 29 de marzo de 2022; la Ley 734 de 2002 solo rige las conductas anteriores a esa fecha. La segunda: la <strong>reserva de la actuación disciplinaria</strong> se funda en el <strong>art. 115 de la Ley 1952</strong>; la reserva de documentos de actuaciones administrativas, en el <strong>art. 24 del CPACA</strong>; y los datos personales, en la <strong>Ley 1581 de 2012</strong> y el art. 15 de la Constitución.</p></div>

      <h4>Qué hace y qué no decide</h4>
      <div class="tabla-wrap">
        <table>
          <thead><tr><th>Lo que usted ejecuta</th><th>Lo que usted no decide</th></tr></thead>
          <tbody>
            <tr><td>Acompañar la diligencia y levantar o apoyar el acta con lo observado.</td><td>Si la diligencia procede o qué se decreta en ella.</td></tr>
            <tr><td>Identificar, rotular, embalar e inventariar los elementos.</td><td>Qué valor probatorio tiene cada elemento.</td></tr>
            <tr><td>Mantener la cadena de custodia y registrar cada traspaso.</td><td>Si una ruptura conduce o no a excluir la prueba.</td></tr>
            <tr><td>Practicar la prueba técnica delegada y rendir el informe.</td><td>La calificación jurídica del hecho ni la falta.</td></tr>
            <tr><td>Documentar discrepancias, novedades y negativas.</td><td>Cómo se resuelven: eso lo dispone el competente.</td></tr>
            <tr><td>Radicar, foliar, clasificar y conservar la reserva.</td><td>Quién puede acceder a la actuación reservada.</td></tr>
          </tbody>
        </table>
      </div>
      <p>La columna derecha no es una lista de prohibiciones antipáticas: es el reparto de competencias que garantiza el debido proceso (art. 29 de la Constitución) y el principio de legalidad de la función administrativa (arts. 6 y 209). Quien decide debe tener la competencia legal; quien ejecuta debe ejecutar bien y documentar. Cuando el técnico decide, la decisión queda viciada y el trabajo técnico se pierde con ella.</p>

      <div class="ejemplo"><div class="ejemplo-head">🏛️ Ejemplo 1 · El caso que lo acompañará en toda la guía</div><div class="ejemplo-body">
        <p>Usted es Técnico Investigador de la Dirección Nacional de Investigaciones Especiales. Paola, jefa del grupo, le informa que mañana a las 7:00 a. m. se adelantará una diligencia en una <strong>dependencia de Yumbo</strong>: en una actuación disciplinaria por presunta irregularidad en la administración de un almacén de bienes se decretó una inspección y el aseguramiento de documentos y de dos equipos de cómputo. Ricardo, el servidor competente, dirige la diligencia; usted practica la parte técnica que le fue delegada por escrito. Mauricio, el funcionario a cargo del almacén, los atenderá. Con ese hilo recorrerá los módulos de hoy: la apertura y el acta, la logística, las verificaciones, el inventario, la custodia, las novedades, el registro fotográfico, el expediente y el informe.</p>
      </div></div>

      <div class="practica"><div class="practica-head">🛠️ Práctica · ¿Apoyo o extralimitación?</div><div class="practica-body">
        <p>Durante la diligencia Ricardo sale a atender una llamada. Mauricio le dice a usted: «Dígame de una vez si esto me va a costar el puesto». Dos respuestas posibles. Débil: «No parece grave, tranquilo». Correcta: «No me corresponde anticipar nada sobre el resultado; mi función es verificar y dejar constancia de lo observado. Quien conduce la actuación le informará lo que proceda». La primera opina sobre el fondo y compromete la imparcialidad; la segunda informa el límite sin maltratar a nadie.</p>
      </div></div>

      <div class="checkpoint">
        <div class="cp-tag">✋ Punto de control</div>
        <p class="cp-q">La diligencia terminó, el acta está lista y Ricardo no ha llegado. Mauricio pide que alguien firme el acta para poder cerrar el almacén. ¿Qué hace?</p>
        <div class="cp-opts">
          <div class="cp-op" data-ok="0" data-exp="Conocer los hechos no da la competencia para suscribir el acta que le corresponde a quien dirige la diligencia. La competencia es reglada.">La firmo yo, porque estuve presente y conozco los hechos mejor que nadie.</div>
          <div class="cp-op" data-ok="0" data-exp="Una autorización verbal no crea competencia. Debe constar en la ley, el reglamento o un acto formal de asignación o delegación.">La firmo, pero solo si mi jefe me lo autoriza verbalmente por teléfono.</div>
          <div class="cp-op" data-ok="1" data-exp="Correcto: se deja constancia de lo ocurrido y del estado del acta, se informa por el canal y decide quien tiene la competencia para suscribirla.">Dejo constancia escrita de que el acta quedó terminada y sin suscribir, informo la situación por el canal institucional y espero la instrucción del despacho.</div>
        </div>
        <div class="cp-fb"></div>
      </div>
    </div>
  </div>

  <div class="modulo">
    <div class="modulo-head"><span class="modulo-n">3</span>'''

# --------------------------------------------------- módulo 4 de la base, nuevo
MOD_VERIF = '''<h3>Verificaciones de apoyo dentro de la investigación disciplinaria</h3></div>
    <div class="def-panel"><span class="def-label">Definición</span>
      <p>Una <mark>verificación</mark> es el cotejo ordenado de un dato, un documento o un elemento contra una fuente confiable para <strong>comprobar si corresponde con lo que se afirma</strong>. Como Técnico Investigador usted apoya esas verificaciones dentro de la actuación: levanta la información, la organiza y reporta el resultado, <strong>sin calificar su alcance jurídico</strong>.</p>
    </div>
    <div class="b-texto">
      <p>Una investigación disciplinaria se compone de muchas verificaciones pequeñas que juntas arman un cuadro. La lógica es siempre la misma: <mark>fuente A contra fuente B</mark>, y lo que aparece es coincidencia, faltante, exceso o diferencia de descripción. Lo que cambia es qué se coteja contra qué.</p>
      <div class="tabla-wrap">
        <table>
          <thead><tr><th>Tipo de verificación</th><th>Qué se coteja</th><th>Qué se reporta</th></tr></thead>
          <tbody>
            <tr><td><strong>Documental</strong></td><td>El documento aportado contra el registro oficial que debería respaldarlo: una resolución contra el libro radicador, un soporte contra el comprobante.</td><td>Coincidencias, faltantes y soportes no hallados, con el folio donde consta cada uno.</td></tr>
            <tr><td><strong>Física de elementos</strong></td><td>El elemento que se tiene a la vista contra su rótulo y su registro de custodia, y contra el acta que lo describió.</td><td>Cantidad, descripción y estado observados; sobrantes, faltantes y diferencias de descripción.</td></tr>
            <tr><td><strong>De inventario de bienes</strong></td><td>Las existencias reales contra el registro de inventario de la dependencia.</td><td>Diferencias con su magnitud exacta, sin atribuirles causa.</td></tr>
            <tr><td><strong>De registros de acceso y de sistemas</strong></td><td>Las bitácoras de ingreso, los registros de usuario y las trazas del sistema contra lo que se afirma sobre quién hizo qué y cuándo.</td><td>Los registros tal como están, con su fecha, hora y origen, y la forma en que se obtuvieron.</td></tr>
            <tr><td><strong>De ubicación y contacto</strong></td><td>La dirección, la dependencia y el responsable contra los certificados y, si se dispone, la constatación en el sitio.</td><td>Dirección, dependencia y responsable verificados, y lo que no pudo verificarse.</td></tr>
            <tr><td><strong>De consistencia del expediente</strong></td><td>Lo que dicen las actas contra lo que contiene el expediente: folios, anexos, inventario y registro de custodia.</td><td>Consistencias e inconsistencias, con folio.</td></tr>
          </tbody>
        </table>
      </div>

      <p>Dos advertencias son indispensables. La primera: <mark>verificar no es concluir</mark>. Si usted encuentra que un soporte no aparece, eso es lo que reporta: que no aparece. No que fue ocultado, ni que hubo irregularidad, ni que alguien incumplió un deber. La segunda: <mark>no se amplía el objeto por cuenta propia</mark>. Si la delegación le encarga verificar un equipo y usted advierte algo relevante en otro, deja constancia de lo observado e informa, para que el competente decida si amplía el encargo por escrito.</p>

      <div class="ejemplo"><div class="ejemplo-head">🏛️ Ejemplo 4 · Verificación física frente al acta</div><div class="ejemplo-body">
        <p>En la diligencia de Yumbo le asignan verificar el contenido de <strong>20 cajas de archivo</strong> contra el acta de entrega que la dependencia suscribió en su momento. El acta relaciona 2.400 folios de un tipo determinado de expediente. Usted cuenta 2.350 folios de esa descripción y encuentra además 160 folios de un tipo que el acta no relaciona. Su papel de trabajo registra las dos diferencias —50 folios de menos y 160 no relacionados—, con fotografías y con el rótulo de cada caja. <strong>No escribe «hubo ocultamiento de documentos»: escribe lo contado.</strong> Ricardo hará el análisis jurídico.</p>
      </div></div>

      <div class="practica"><div class="practica-head">🛠️ Práctica · Antes de reportar, vuelva a contar</div><div class="practica-body">
        <p>Si una diferencia es grande o importante, cuéntela dos veces y, si es posible, con otro servidor como testigo del segundo conteo. Deje constancia de que hubo recuento y de quién lo acompañó. Un error de conteo suyo se convierte, aguas abajo, en un hecho falso dentro de una decisión, y el primero que queda expuesto es usted.</p>
      </div></div>

      <div class="ojo"><b>👁️ Ojo en la prueba</b><p>Las opciones que «resuelven» el caso suelen ser las incorrectas: completar un dato de memoria, pedirle al verificado que explique la diferencia, ampliar el objeto para dejar el asunto cerrado, o escribir la diferencia como si ya tuviera una causa. La opción correcta casi siempre consiste en <strong>consignar con precisión lo verificado, documentar lo que no pudo verificarse y poner el resto en conocimiento de quien decide</strong>.</p></div>

      <div class="checkpoint">
        <div class="cp-tag">✋ Punto de control</div>
        <p class="cp-q">Verificando un inventario, usted halla 38 unidades donde el registro relaciona 36. Mauricio le explica que «las dos sobrantes son de otra dependencia y alguien las dejó ahí». ¿Qué consigna?</p>
        <div class="cp-opts">
          <div class="cp-op" data-ok="0" data-exp="Aceptar la explicación y ajustar la cifra es sustituir el hecho verificado por la versión de un tercero. Lo verificado son 38.">Consigno 36 unidades y anoto que las dos restantes son de otra dependencia, según lo informado.</div>
          <div class="cp-op" data-ok="1" data-exp="Correcto: el hecho verificado es 38, la explicación es una manifestación de un tercero y se consigna como tal, sin asumirla ni descartarla.">Consigno que se contaron 38 unidades y que el registro relaciona 36, y anoto textualmente la explicación de Mauricio como manifestación suya, sin asumirla.</div>
          <div class="cp-op" data-ok="0" data-exp="Calificar el sobrante como irregularidad es concluir, y concluir no es su función. El competente valora.">Consigno que hay un sobrante de dos unidades que constituye una irregularidad en el manejo del inventario.</div>
        </div>
        <div class="cp-fb"></div>
      </div>
    </div>
  </div>

  <div class="modulo">
    <div class="modulo-head"><span class="modulo-n">6</span>'''

# --------------------------------------------------- módulo 7 de la base, nuevo
MOD_CUSTODIA = '''<h3>Cadena de custodia: eslabones, almacén de evidencias y responsables</h3></div>
    <div class="def-panel"><span class="def-label">Definición</span>
      <p>La <mark>cadena de custodia</mark> es el procedimiento que garantiza que un elemento material probatorio o una evidencia física se conserve <strong>sin alteración, identificado y con registro de cada persona que lo recibe, manipula o traslada</strong>, desde su hallazgo hasta su destino final. Es el hilo que permite afirmar, meses después, que lo que se presenta es lo mismo que se recolectó.</p>
    </div>
    <div class="b-texto">
      <p>Su régimen está en los <strong>artículos 254 a 266 de la Ley 906 de 2004</strong> y en el Manual de Cadena de Custodia que los desarrolla. En lo disciplinario esas reglas se aplican por la vía del <strong>artículo 116 de la Ley 1952</strong>, que remite a la Ley 600 de 2000 cuando la PGN ejerce funciones de policía judicial, y por los procedimientos internos de la entidad. Cuatro ideas lo resumen: <strong>identificación</strong> (cada elemento tiene un rótulo único), <strong>integridad</strong> (el embalaje y las condiciones impiden la alteración), <strong>continuidad</strong> (no hay tramos sin responsable conocido) y <strong>registro</strong> (cada traspaso consta por escrito, con fecha, hora, estado y firma).</p>

      <h4>Los eslabones</h4>
      <div class="tabla-wrap">
        <table>
          <thead><tr><th>Eslabón</th><th>Quién responde</th><th>Qué debe quedar registrado</th></tr></thead>
          <tbody>
            <tr><td>Hallazgo y recolección</td><td>Quien recolecta, por delegación escrita</td><td>Lugar, fecha y hora, descripción, estado, quién estuvo presente, rótulo asignado</td></tr>
            <tr><td>Embalaje y rotulado</td><td>Quien recolecta</td><td>Tipo de embalaje, número de precinto, número de rótulo, fotografías del estado previo</td></tr>
            <tr><td>Traslado</td><td>Quien transporta</td><td>De quién a quién, fecha y hora de entrega y de recepción, estado en ambos extremos, firmas</td></tr>
            <tr><td>Almacenamiento</td><td>El custodio del almacén de evidencias</td><td>Ubicación asignada, condiciones, acceso restringido, novedades</td></tr>
            <tr><td>Examen o análisis</td><td>Quien practica la prueba técnica</td><td>Apertura y cierre del embalaje bajo acta, método empleado, nuevo precinto</td></tr>
            <tr><td>Devolución o disposición final</td><td>La autoridad competente</td><td>Acto que la ordena y acta de entrega</td></tr>
          </tbody>
        </table>
      </div>
      <p>La regla que gobierna todos los eslabones es una sola: <mark>cada traspaso se documenta en el momento</mark>. Un registro que se completa «después, de memoria» no acredita nada, y si además se corrige sin dejar rastro, lo que antes era un vacío se convierte en una sospecha.</p>

      <h4>El almacén de evidencias y el custodio</h4>
      <p>El elemento asegurado queda en un <strong>almacén de evidencias</strong> con acceso restringido, ubicación asignada y registro de entradas y salidas. Si un elemento sale para una verificación y regresa, se registran <strong>los dos movimientos</strong>, con el estado en que salió y en que volvió. El <strong>custodio</strong> responde por lo que tiene bajo su guarda, pero la entidad no se desentiende: conserva el deber de supervisión mediante visitas, verificación periódica de existencias y exigencia de informes. Cuando la custodia queda en un tercero, la relación debe estar formalizada.</p>
      <p>Hay un aspecto que suele subestimarse: la <strong>verificación periódica de existencias</strong>. Aunque el elemento esté bien guardado, conviene confrontar cada tanto el inventario con lo físico y con el registro de custodia. La periodicidad la fija el procedimiento interno, no el técnico; usted puede apoyar esa verificación y dejar constancia de lo hallado.</p>
      <p>Y existe un aspecto ético que no debe pasarse por alto: el elemento asegurado puede tener valor económico o contener información sensible, y un almacén de evidencias es un ambiente donde las oportunidades de abuso crecen. Si un precinto aparece roto, se deja constancia inmediata y se informa; <strong>jamás se reemplaza en silencio</strong>. Sustituir un precinto o una caja para que el inventario cuadre no es un arreglo administrativo: es adulterar la prueba, con consecuencias disciplinarias y penales.</p>

      <div class="ejemplo"><div class="ejemplo-head">🏛️ Ejemplo 7 · Marcela recibe los elementos</div><div class="ejemplo-body">
        <p>A las 3:30 p. m. llegan al almacén de evidencias las 20 cajas de archivo y los dos equipos. Marcela, la custodia, verifica con usted rótulo por rótulo, confronta los precintos, anota la ubicación asignada a cada bulto y firma la recepción indicando fecha, hora y estado. Una caja presenta una esquina hundida: se describe la afectación, se fotografía y se consigna en el registro. Nadie la reembala por su cuenta. A partir de ese momento el eslabón es de Marcela, y el registro lo prueba.</p>
      </div></div>

      <div class="ojo"><b>👁️ Ojo en la prueba</b><p>El efecto de una ruptura lo marca el <strong>art. 158 de la Ley 1952</strong>: la prueba recaudada sin las formalidades sustanciales se tendrá como <strong>inexistente</strong>. Eso es distinto de la <strong>nulidad de pleno derecho del art. 29 de la Constitución</strong>, que opera cuando la prueba se obtuvo con violación del debido proceso. La prueba escrita juega con esa diferencia: inexistencia por defecto de formalidades, nulidad por violación de derechos.</p></div>

      <div class="checkpoint">
        <div class="cp-tag">🏋️ Ejercicio práctico</div>
        <p class="cp-q">Al llegar al almacén de evidencias encuentra que una caja rotulada con el número 075 no está en la ubicación registrada. ¿Qué debe hacer?</p>
        <div class="cp-opts">
          <div class="cp-op" data-ok="0" data-exp="La demora aumenta el riesgo y deja un tramo sin responsable conocido. Una novedad de este tipo exige reporte y verificación inmediata.">Esperar unos días por si aparece.</div>
          <div class="cp-op" data-ok="1" data-exp="Correcto: búsqueda razonable, reporte inmediato y acta. Así se protege la trazabilidad y se activan las medidas del caso.">Buscarla en el área, informar de inmediato a mi superior y al custodio, y levantar acta de novedad con constancia de lo verificado.</div>
          <div class="cp-op" data-ok="0" data-exp="Reemplazar una caja es adulterar la prueba. Es una falta gravísima con consecuencias disciplinarias y penales.">Reemplazarla con otra caja similar para que el inventario cuadre.</div>
        </div>
        <div class="cp-fb"></div>
      </div>
    </div>
  </div>

  <div class="modulo">
    <div class="modulo-head"><span class="modulo-n">8</span>'''

# --------------------------------------------------------------- reensamblado
CAB, MODS = modulos(SEC[2])
M = dict(MODS)
M[1], M[4], M[7] = MOD_ROL, MOD_VERIF, MOD_CUSTODIA
ORDEN = [1, 2, 3, 4, 6, 7, 8, 10, 11, 12]   # fuera el 5 (medidas cautelares) y el 9 (destrucción)
SEC[2] = CAB_NUEVA + EMP_MOD + ''.join(M[n] for n in ORDEN)

# ------------------------------------------------- fugas de los módulos que se conservan
SEC = aplicar_todas(SEC, [
    # el fundamento de la reserva disciplinaria NO es el Estatuto Tributario
    ('<tr><td>Información tributaria reservada</td><td>Reserva de la información tributaria (Estatuto Tributario, art. 583)</td>',
     '<tr><td>Actuación disciplinaria reservada</td><td>Reserva de la actuación disciplinaria (Ley 1952 de 2019, art. 115)</td>'),
    # la base apoyaba las inspecciones en facultades de fiscalización tributaria
    ('que se apoyan en las facultades de fiscalización e investigación del Estatuto Tributario; entre ellas se cuentan las <strong>constataciones</strong> sobre el cumplimiento de obligaciones formales como la facturación.',
     'que se apoyan en los medios de prueba del art. 149 de la Ley 1952 y en la colaboración técnica que el art. 156 permite solicitar a cualquier organismo del Estado; entre ellas se cuentan las <strong>constataciones</strong> sobre el cumplimiento de deberes formales de la dependencia.'),
    ('En materia cambiaria hay verificaciones documentales y, en ocasiones, visitas.',
     'En materia de bienes y archivos hay verificaciones documentales y, en ocasiones, constataciones en el sitio.'),
    # el acta no habla de contrabando
    ('“La bodega estaba llena de mercancía de contrabando”', '“El almacén estaba lleno de bienes de procedencia irregular”'),
    ('evasión, contrabando, corrupción u otras irregularidades', 'faltas disciplinarias, corrupción u otras irregularidades'),
    # unidad de conteo y ejemplo de inventario: nada de estibas ni de electrodomésticos
    ('unidad, caja, estiba, kilogramo, metro, par', 'unidad, folio, caja, carpeta, kilogramo, metro'),
    ('Cuando la mercancía es homogénea y voluminosa, es tentador contar por estiba multiplicando.',
     'Cuando el elemento es homogéneo y voluminoso, es tentador contar una caja y multiplicar.'),
    ('Mercancía: cajas de cartón con electrodomésticos pequeños. Una línea completa podría decir: “Bulto 047. 12 licuadoras eléctricas, marca visible ‘X’, referencia ‘Y’, voltaje impreso 110 V, cajas individuales selladas, una caja con esquina',
     'Elemento: cajas de archivo con carpetas de expedientes. Una línea completa podría decir: “Bulto 047. 12 carpetas de expediente, rotuladas a mano con los números 1001 a 1012, tapa de cartón, carpetas individuales con gancho legajador, una carpeta con esquina'),
    ('Ahora compara: “licuadoras, 12”.', 'Ahora compare: “carpetas, 12”.'),
    # el caso de la base trata de calzado de marca; aquí el elemento es documental
    ('60 cajas con calzado deportivo', '60 cajas con carpetas de expediente'),
    ('estado interno del producto (calzado con moho en la parte inferior)',
     'estado interno del contenido (carpetas con humedad y moho en el borde inferior)'),
    ('moho visible en 8 de 36 pares de calzado de la caja 091',
     'moho visible en 8 de las 36 carpetas de la caja 091'),
    # el ROS es una figura de prevención del lavado de activos, no disciplinaria
    ('Un <mark>reporte de operación sospechosa (ROS)</mark> informa operaciones inusuales que no tienen explicación razonable, con fines de prevención del lavado de activos y la financiación del terrorismo.',
     'Un <mark>informe de servidor público</mark> pone en conocimiento del competente hechos conocidos en ejercicio del cargo que pueden constituir falta disciplinaria, con el deber de reserva que la actuación impone.'),
    ('<tr><td>ROS y su existencia</td><td>Normas de prevención del LA/FT y reserva del reporte</td>',
     '<tr><td>Existencia de la actuación</td><td>Reserva de la actuación disciplinaria (Ley 1952 de 2019, art. 115)</td>'),
    # los módulos 5 y 9 (medidas cautelares y destrucción) quedaron fuera: las
    # listas de los módulos 10 y 12 no pueden seguir remitiendo a ellos
    ('soporte de la destrucción, comunicaciones con el depositario',
     'soporte de la disposición ordenada, comunicaciones con el custodio'),
    ('novedades, destrucción, denuncia radicada y respuestas',
     'novedades, denuncia radicada y respuestas'),
    ('se concilia con las entregadas, destruidas y devueltas',
     'se concilia con las entregadas y devueltas'),
    # concordancia que la lista genérica no alcanza porque hay una etiqueta en medio
    ('las <strong>aprehensiones</strong> con su inventario', 'los <strong>aseguramientos</strong> con su inventario'),
    ('las diligencias de control posterior', 'las diligencias de verificación'),
], estricto=False)

# ----------------------------------------- reenfoque de identidad de la base
# OJO con el género. La base es femenina en sus sustantivos clave («la
# mercancía», «la bodega», «la aprehensión») y mapearlos a masculinos dejaba
# 43 concordancias rotas visibles en la primera lectura: «el elemento física»,
# «la almacén de evidencia», «Una aseguramiento», «La elemento pasa a la
# Nación». La solución para «mercancía» es mapearla a «evidencia», que además
# de ser el término correcto para esta guía (EMP y EF) es femenino, así que
# toda la concordancia sobrevive sola. Para «bodega» y «aprehensión» no hay
# equivalente femenino correcto, así que se corrigen los artículos y
# demostrativos uno por uno, y al final queda una red de seguridad.
SEC = aplicar_todas(SEC, [
    ('<div class="box ojo"><div class="box-title">👁️ Ojo en la prueba</div>', '<div class="ojo"><b>👁️ Ojo en la prueba</b>'),
    ('<div class="box ojo"><div class="box-title">👀 Ojo en la prueba</div>', '<div class="ojo"><b>👀 Ojo en la prueba</b>'),
    ('investigaciones tributarias, aduaneras y cambiarias', 'investigaciones disciplinarias'),
    ('tributarias, aduaneras y cambiarias', 'disciplinarias'),
    ('tributario, aduanero y cambiario', 'disciplinario'),
    ('tributaria, aduanera y cambiaria', 'disciplinaria'),
    ('operaciones sospechosas', 'hallazgos relevantes'),
    # mercancía → evidencia: femenino a femenino, la concordancia se conserva
    ('mercancías aprehendidas', 'evidencias aseguradas'),
    ('mercancía aprehendida', 'evidencia asegurada'),
    ('las mercancías', 'las evidencias'), ('la mercancía', 'la evidencia'),
    ('Las mercancías', 'Las evidencias'), ('La mercancía', 'La evidencia'),
    ('de mercancías', 'de evidencias'), ('de mercancía', 'de evidencia'),
    ('mercancías', 'evidencias'), ('mercancía', 'evidencia'),
    ('Mercancías', 'Evidencias'), ('Mercancía', 'Evidencia'),
    # bodega → almacén de evidencias: femenino a masculino, hay que ajustar
    ('las bodegas', 'los almacenes de evidencias'), ('unas bodegas', 'unos almacenes de evidencias'),
    ('Las bodegas', 'Los almacenes de evidencias'),
    ('la bodega', 'el almacén de evidencias'), ('una bodega', 'un almacén de evidencias'),
    ('esa bodega', 'ese almacén de evidencias'), ('esta bodega', 'este almacén de evidencias'),
    ('La bodega', 'El almacén de evidencias'), ('Una bodega', 'Un almacén de evidencias'),
    ('Esa bodega', 'Ese almacén de evidencias'), ('Esta bodega', 'Este almacén de evidencias'),
    ('bodegas', 'almacenes de evidencias'), ('bodega', 'almacén de evidencias'),
    ('Bodegas', 'Almacenes de evidencias'), ('Bodega', 'Almacén de evidencias'),
    ('depositarias', 'custodias'), ('depositarios', 'custodios'),
    ('depositaria', 'custodia'), ('depositario', 'custodio'),
    ('Depositaria', 'Custodia'), ('Depositario', 'Custodio'),
    ('aduanero', 'disciplinario'), ('aduanera', 'disciplinaria'),
    ('tributario', 'disciplinario'), ('tributaria', 'disciplinaria'),
    ('cambiario', 'disciplinario'), ('cambiaria', 'disciplinaria'),
    ('contribuyentes', 'servidores investigados'), ('contribuyente', 'servidor investigado'),
    ('la DIAN', 'la PGN'), ('DIAN', 'PGN'),
    ('Analista II', 'Técnico Investigador'), ('Analista I', 'Técnico Investigador'),
    ('Analistas', 'Técnicos Investigadores'), ('Analista', 'Técnico Investigador'),
    ('AII-01', '4TI15O-01'), ('AII', '4TI15O'),
    ('decisión de aprehensión', 'decisión de aseguramiento'),
    ('acta de aprehensión', 'acta de aseguramiento'),
    # aprehensión → aseguramiento: femenino a masculino, hay que ajustar
    ('las aprehensiones', 'los aseguramientos'), ('Las aprehensiones', 'Los aseguramientos'),
    ('una aprehensión', 'un aseguramiento'), ('Una aprehensión', 'Un aseguramiento'),
    ('la aprehensión', 'el aseguramiento'), ('La aprehensión', 'El aseguramiento'),
    ('esa aprehensión', 'ese aseguramiento'), ('esta aprehensión', 'este aseguramiento'),
    ('aprehensiones', 'aseguramientos'), ('aprehensión', 'aseguramiento'), ('se aprehenda', 'se asegure'),
    ('Si se aprehendió, es porque ya se determinó que es ilegal', 'Si se aseguró un elemento, es porque ya se determinó que hubo falta'),
    ('aprehendió', 'aseguró'),
    ('aprehende', 'asegura'), ('aprehendido', 'asegurado'), ('aprehendida', 'asegurada'),
    ('contrabando y evasión', 'irregularidades administrativas'),
    ('lavado de activos', 'posibles delitos'),
    ('división de fiscalización', 'Dirección Nacional de Investigaciones Especiales'),
    ('fiscalización y liquidación', 'investigación disciplinaria'),
    ('Casos tipo CNSC', 'Casos tipo prueba'),
    ('trampas favoritas de la CNSC', 'trampas favoritas de la prueba'),
    ('la CNSC', 'la prueba'), ('CNSC', 'la prueba escrita'),
], estricto=False)

# Red de seguridad de concordancia: si algún reemplazo dejó un artículo o un
# demostrativo femenino delante de uno de los sustantivos masculinos que
# introducimos, se corrige aquí. Es el último filtro, igual que limpieza_rol.
_CONC = []
for _n in ('almacén', 'almacenes', 'aseguramiento', 'aseguramientos', 'elemento', 'elementos',
           'custodio', 'custodios', 'inventario', 'rótulo', 'precinto', 'bulto'):
    _pl = _n.endswith('s')
    for _mal, _bien in ((('las', 'los'), ('unas', 'unos'), ('esas', 'esos'), ('estas', 'estos'))
                        if _pl else
                        (('la', 'el'), ('una', 'un'), ('esa', 'ese'), ('esta', 'este'))):
        _CONC.append((f'{_mal} {_n}', f'{_bien} {_n}'))
        _CONC.append((f'{_mal.capitalize()} {_n}', f'{_bien.capitalize()} {_n}'))
SEC = aplicar_todas(SEC, _CONC, estricto=False)
SEC = aplicar_todas(SEC, limpieza_rol(), estricto=False)
# ---------------------------------------------------------------------------
# Secciones 0, 1 y 3 a 8 de la base están escritas sobre el caso ADUANERO
# (aprehensión, decomiso, retención, inmovilización, destrucción de mercancía
# averiada, ROS, bodegas, depositarios, calzado con moho). Ninguna lista de
# reemplazos las vuelve correctas, porque las figuras mismas no existen en la
# actuación disciplinaria de la PGN. Se reescriben completas.
# ---------------------------------------------------------------------------

SEC[0] = '''  <span class="eyebrow">Sección 1 · Objetivo</span>
  <h2 class="sec-title">🎯 ¿Qué va a aprender hoy?</h2>
  <div class="narr"><span class="narr-tag">📍 El caso que lo acompaña hoy</span>
    <p>Son las 6:45 a. m. y está frente a una dependencia en Yumbo. Paola, la jefa del grupo, le entregó ayer la delegación escrita; Ricardo, el servidor competente que dirige la actuación, ya está en la puerta. En una investigación disciplinaria por presunta irregularidad en la administración de un almacén de bienes se decretó una inspección, y usted practica la parte técnica: identificar, rotular e inventariar los documentos y los dos equipos de cómputo que se van a asegurar, dejarlos bajo cadena de custodia, armar la carpeta y, más adelante, tramitar con reserva una denuncia que llegará. <strong>Usted no decide qué pasa con esos elementos, pero sin su trabajo nadie podrá decidir bien.</strong></p>
    <p>Hoy recorrerá, paso a paso, el mismo caso: la apertura de la diligencia y su acta, la logística, las verificaciones de apoyo, el inventario, la cadena de custodia, las discrepancias y novedades, el registro fotográfico, la evidencia digital, la trazabilidad documental del expediente y el informe técnico con el que su trabajo entra a la actuación.</p>
  </div>
  <div class="card card-lead"><p>Al terminar esta guía dominará:</p>
    <ul class="lista">
      <li>El <strong>alcance de su cargo</strong>: qué apoya, qué no decide y cómo evitar la extralimitación.</li>
      <li>Qué son un <strong>EMP y una EF</strong> y qué garantiza exactamente la cadena de custodia.</li>
      <li>Cómo se practica y se documenta una <strong>diligencia</strong>: acta, constancias y negativas a firmar.</li>
      <li>La <strong>logística</strong> de la actuación y las <strong>verificaciones de apoyo</strong> dentro de la investigación.</li>
      <li>El <strong>inventario</strong> paso a paso: delimitar, reconocer, definir la unidad, contar, describir y verificar.</li>
      <li>Los <strong>eslabones</strong> de la cadena de custodia, el almacén de evidencias y el papel del custodio.</li>
      <li>Cómo manejar <strong>discrepancias, novedades y registro fotográfico</strong>, y qué hacer con un precinto roto.</li>
      <li>El tratamiento de la <strong>evidencia digital</strong> y los límites del art. 15 de la Constitución.</li>
      <li>La <strong>gestión documental</strong>, la foliación y el manejo reservado de la actuación (art. 115 de la Ley 1952).</li>
      <li>Cómo se expresan en la práctica la <strong>ética, la comunicación y el trabajo en equipo</strong>.</li>
    </ul>
  </div>
  <div class="box gold"><div class="box-title">💎 La promesa de esta guía</div>
    <p>Al cerrar el día sabrá ejecutar, documentar y defender cada actuación de apoyo que hace su cargo, y reconocerá en segundos qué opción de una pregunta de juicio situacional respeta su función y cuál se la salta. Su <mark>criterio de apoyo</mark> es lo que se evalúa: informar, documentar, no alterar y no decidir lo que no le corresponde.</p>
  </div>
'''

SEC[1] = '''  <span class="eyebrow">Sección 2 · Importancia</span>
  <h2 class="sec-title">⭐ ¿Por qué este tema es clave para su prueba?</h2>
  <p>Este es el día más práctico del curso y el que más se parece a su trabajo diario. Mientras otras guías enseñan el marco sustantivo (el Código General Disciplinario, el régimen probatorio, la policía judicial), esta enseña <mark>lo que usted hace con sus manos y su criterio</mark> en el nivel técnico: recolectar, identificar, inventariar, custodiar y documentar.</p>
  <p>La prueba de juicio situacional rara vez pregunta por la definición de un concepto: lo pone en un almacén de evidencias, ante un acta o frente a un tercero que presiona, y le pide escoger la actuación más apropiada entre varias opciones plausibles. Las opciones incorrectas casi nunca son absurdas: son <strong>correctas a medias</strong>. Hacen algo útil pero se extralimitan, o actúan bien pero sin documentar, o actúan con rapidez pero antes de tiempo. Por eso esta guía insiste en el método: <mark>verifique, documente, informe y no decida lo que no le corresponde</mark>.</p>
  <p>Además, estas funciones están en el centro de dos competencias comportamentales de alto nivel: el <strong>comportamiento ético</strong> y la <strong>gestión de información reservada</strong>. Un error en el almacén de evidencias o con una denuncia tiene consecuencias disciplinarias, penales y de imagen. Dominar el procedimiento es la mejor forma de protegerse.</p>
  <div class="box info"><div class="box-title">ℹ️ Lo que conecta con otras guías</div>
    <p>Aquí aplica lo que estudió en el régimen probatorio disciplinario (arts. 147 a 158 de la Ley 1952: aseguramiento, apoyo técnico e inexistencia), en policía judicial (arts. 200 a 216 y 254 a 266 de la Ley 906 de 2004), en la Constitución aplicada a la investigación (arts. 15, 28 y 29) y en gestión documental (foliación, tablas de retención y archivo). Esta guía es el puente práctico entre todas ellas.</p>
  </div>
'''

SEC[3] = '''  <span class="eyebrow">Sección 4 · Comparaciones</span>
  <h2 class="sec-title">⚖️ No los confundas</h2>
  <p>Las distinciones más peligrosas de este tema, donde las opciones de la prueba juegan con matices.</p>

  <div class="tabla-wrap"><table>
    <thead><tr><th>Inexistencia de la prueba (art. 158, Ley 1952)</th><th>Nulidad de pleno derecho (art. 29, Constitución)</th></tr></thead>
    <tbody>
      <tr><td>Opera cuando la prueba se recaudó <strong>sin las formalidades sustanciales</strong> o desconociendo derechos fundamentales</td><td>Opera cuando la prueba se obtuvo <strong>con violación del debido proceso</strong></td></tr>
      <tr><td>Es una regla del Código General Disciplinario</td><td>Es una regla constitucional, aplicable a toda actuación</td></tr>
      <tr><td>El elemento se tiene por no incorporado a la actuación</td><td>La prueba es nula de pleno derecho</td></tr>
      <tr><td>Un rótulo ausente o un eslabón sin registro llevan aquí</td><td>Un examen sin la autorización que la ley exige lleva aquí</td></tr>
    </tbody>
  </table></div>
  <div class="box warn"><div class="box-title">⚠️ Trampa típica</div><p>Tratar las dos como sinónimos. La prueba escrita construye distractores intercambiando una por la otra: inexistencia por defecto de formalidades, nulidad por violación de derechos.</p></div>

  <div class="tabla-wrap"><table>
    <thead><tr><th>Comisión (art. 152, Ley 1952)</th><th>Delegación de funciones de policía judicial (art. 155)</th></tr></thead>
    <tbody>
      <tr><td>El competente <strong>encarga a otro servidor o a una personería</strong> la práctica de una prueba determinada</td><td>El competente <strong>habilita funciones de policía judicial</strong> para practicar pruebas técnicas</td></tr>
      <tr><td>Su objeto es la prueba que se encarga</td><td>Su objeto es la facultad que se habilita y la prueba a la que sirve</td></tr>
      <tr><td colspan="2" style="text-align:center"><strong>Las dos son escritas y están acotadas a lo encargado.</strong> Ampliarlas de palabra, o por iniciativa propia, es actuar sin título.</td></tr>
    </tbody>
  </table></div>
  <div class="box warn"><div class="box-title">⚠️ Trampa típica</div><p>Creer que la diferencia es de jerarquía —la comisión al superior y la delegación al subalterno— o que el alcance de lo que cada una permite es el mismo. Lo que las distingue es el objeto, y las dos obligan a mantenerse dentro de lo escrito.</p></div>

  <div class="tabla-wrap"><table>
    <thead><tr><th>Rótulo</th><th>Registro de cadena de custodia</th></tr></thead>
    <tbody>
      <tr><td>Identificación <strong>física</strong> adherida al elemento o a su embalaje</td><td>Documento que consigna <strong>cada traspaso</strong> del elemento</td></tr>
      <tr><td>Garantiza la <strong>identidad</strong>: que es el mismo</td><td>Garantiza la <strong>continuidad</strong>: que no hay tramos sin responsable</td></tr>
      <tr><td>Se asigna al recolectar, con número único</td><td>Se diligencia en cada entrega y en cada recepción</td></tr>
      <tr><td>Si falta, no se puede individualizar el elemento</td><td>Si falta un eslabón, no se puede acreditar quién lo tuvo</td></tr>
    </tbody>
  </table></div>
  <div class="box warn"><div class="box-title">⚠️ Trampa típica</div><p>Sostener que el rótulo prevalece sobre el registro, o el registro sobre el rótulo, cuando los números no coinciden. No prevalece ninguno: la discrepancia se documenta y se informa <strong>antes</strong> de manipular el elemento.</p></div>

  <div class="tabla-wrap"><table>
    <thead><tr><th>Acta de diligencia</th><th>Constancia</th><th>Acta de novedad</th></tr></thead>
    <tbody>
      <tr><td>Relata la actuación completa</td><td>Registra un hecho puntual o una incidencia</td><td>Registra un cambio en el estado o la ubicación de un elemento</td></tr>
      <tr><td>Suscrita por quien dirige la diligencia y, si se puede, por quien atiende</td><td>Suscrita por quien constata</td><td>Suscrita por quienes verifican y por el custodio</td></tr>
      <tr><td>Se anexa al expediente</td><td>Se anexa al acta o al expediente</td><td>Se anexa al inventario y al registro de custodia</td></tr>
    </tbody>
  </table></div>
  <div class="box warn"><div class="box-title">⚠️ Trampa típica</div><p>Dejar un hecho relevante solo en la libreta personal. Todo lo que afecta el expediente o la custodia debe constar en un documento institucional.</p></div>

  <div class="tabla-wrap"><table>
    <thead><tr><th>Corregir agregando</th><th>Corregir borrando o sustituyendo</th></tr></thead>
    <tbody>
      <tr><td>Nota aclaratoria fechada que conserva el dato inicial</td><td>Tachar, retirar la hoja o reimprimir sin rastro</td></tr>
      <tr><td>Mantiene la trazabilidad</td><td>Rompe la trazabilidad</td></tr>
      <tr><td>Permite explicar la causa del error</td><td>Genera sospecha de manipulación</td></tr>
      <tr><td>Es la práctica correcta</td><td>Es una falta que compromete al servidor</td></tr>
    </tbody>
  </table></div>
  <div class="box warn"><div class="box-title">⚠️ Trampa típica</div><p>Aceptar que «arreglar» un documento sin rastro es válido cuando el error es de forma. Aun los errores de forma se corrigen con nota, no con borrado.</p></div>

  <div class="tabla-wrap"><table>
    <thead><tr><th>Reserva de la actuación disciplinaria (art. 115, Ley 1952)</th><th>Reserva de documentos (art. 24, CPACA)</th><th>Datos personales (Ley 1581 de 2012)</th></tr></thead>
    <tbody>
      <tr><td>Cubre la actuación hasta la citación a audiencia y el pliego de cargos, o hasta el archivo definitivo</td><td>Cubre documentos e informaciones que la ley declara reservados</td><td>Cubre el tratamiento de la información de personas naturales</td></tr>
      <tr><td>No impide a los sujetos procesales ejercer sus derechos</td><td>Se invoca con la norma que la sustenta</td><td>Exige finalidad clara y uso limitado a ella</td></tr>
      <tr><td>Usted no decide quién accede: lo decide el competente</td><td>Usted marca, restringe el acceso y registra las consultas</td><td>Usted no comparte por canales informales</td></tr>
    </tbody>
  </table></div>
  <div class="box warn"><div class="box-title">⚠️ Trampa típica</div><p>Fundar la reserva disciplinaria en una norma que no es la suya. La reserva de la actuación disciplinaria está en el <strong>art. 115 de la Ley 1952</strong>; citar el CPACA o cualquier estatuto sectorial para sostenerla es un error que la prueba sabe aprovechar.</p></div>
'''

SEC[4] = '''  <span class="eyebrow">Sección 5 · Casos</span>
  <h2 class="sec-title">📂 Casos tipo prueba resueltos</h2>
  <p>Situaciones de campo y de oficina resueltas paso a paso con el criterio del Técnico Investigador.</p>
  <div class="caso"><div class="caso-head">📂 Caso 1 · El precinto que apareció roto</div><div class="caso-body"><span class="label">Situación</span><p>Durante la verificación de existencias, Marcela, la custodia del almacén de evidencias, y usted encuentran un precinto roto en una caja asegurada. Ella ofrece reemplazarlo por otro igual y no comentarlo.</p><span class="label">Análisis</span><p>La cadena de custodia exige que toda novedad se documente antes de intervenir. Cambiar el precinto sin registro borra la evidencia de la alteración y deja en duda la integridad de lo que había dentro, que es precisamente lo que la custodia protege.</p><span class="label">Respuesta</span><div class="resp-correcta"><strong>✅ No se cambia el precinto.</strong> Se fotografía, se informa de inmediato, se levanta acta de novedad y solo se reemplaza con autorización y con el consecutivo del nuevo precinto registrado.</div></div></div>
  <div class="caso"><div class="caso-head">📂 Caso 2 · Cifras que no cuadran al cierre</div><div class="caso-body"><span class="label">Situación</span><p>Al conciliar, el inventario relaciona 118 cajas y las actas de entrega y devolución suman 116. Hay dos salidas temporales sin reingreso registrado, ordenadas verbalmente por un servidor del grupo.</p><span class="label">Análisis</span><p>La discrepancia tiene una explicación plausible que debe verificarse: se busca la ubicación física de las cajas, se pide el soporte de la revisión y se documenta. Ajustar las actas para que cuadren convierte una posible pérdida en un error administrativo y destruye la trazabilidad.</p><span class="label">Respuesta</span><div class="resp-correcta"><strong>✅ No se ajustan las actas ni se acusa a nadie.</strong> Se verifica físicamente, se documenta la discrepancia con constancia y fotografías, y se informa a la jefa antes de cerrar.</div></div></div>
  <div class="caso"><div class="caso-head">📂 Caso 3 · La denuncia que alguien quiere conocer</div><div class="caso-body"><span class="label">Situación</span><p>Un compañero de otra área le pide por chat el nombre de quien presentó una denuncia contra un servidor, «para entender el contexto».</p><span class="label">Análisis</span><p>La actuación disciplinaria es reservada por el art. 115 de la Ley 1952, y la identidad del denunciante está además protegida por el deber de reserva y el principio de necesidad de conocer. Un chat es, por añadidura, un canal inadecuado para cualquier dato de la actuación.</p><span class="label">Respuesta</span><div class="resp-correcta"><strong>✅ No comparte la información.</strong> Le indica que, si la necesita por su función, la solicite por el canal formal al responsable del trámite, y no confirma ni desmiente el contenido.</div></div></div>
  <div class="caso"><div class="caso-head">📂 Caso 4 · El dispositivo encendido</div><div class="caso-body"><span class="label">Situación</span><p>En la diligencia hallan un teléfono encendido y desbloqueado. Su delegación se refiere a asegurar el dispositivo. Un compañero le dice que revise el contenido «aprovechando que está abierto, porque si se bloquea ya no se podrá entrar».</p><span class="label">Análisis</span><p>Asegurar no es examinar. El contenido de las comunicaciones está amparado por el art. 15 de la Constitución y su examen exige la autorización que la ley prevea. Practicarlo sin ella no solo excede la delegación: expone la prueba a la nulidad del art. 29 y al régimen de inexistencia del art. 158.</p><span class="label">Respuesta</span><div class="resp-correcta"><strong>✅ Se asegura el dispositivo conforme a lo delegado</strong>, se documenta el estado en que se halló —encendido y desbloqueado—, no se examina el contenido y se informa de inmediato al competente para que disponga.</div></div></div>
  <div class="caso"><div class="caso-head">📂 Caso 5 · Tres cajas con humedad</div><div class="caso-body"><span class="label">Situación</span><p>A los cuatro días, Marcela lo llama porque tres cajas de archivo presentan humedad en la base. Pregunta si las traslada de ubicación y seca los folios antes de informar.</p><span class="label">Análisis</span><p>Hay un riesgo real de pérdida, pero intervenir primero y documentar después deja sin prueba el estado en que se encontró el elemento. La secuencia correcta es documentar, informar y después ejecutar lo que el competente disponga, salvo que exista un riesgo inminente que el procedimiento permita conjurar dejando constancia.</p><span class="label">Respuesta</span><div class="resp-correcta"><strong>✅ Se fotografía y se describe el estado antes de mover nada</strong>, se levanta acta de novedad con fecha, hora, ubicación y bultos afectados, se informa de inmediato y se ejecuta la instrucción del despacho, registrando cada movimiento en el registro de custodia.</div></div></div>
  <div class="caso"><div class="caso-head">📂 Caso 6 · El documento que «falta» en el expediente</div><div class="caso-body"><span class="label">Situación</span><p>Al foliar advierte que el recibo de entrega de un oficio no está en el expediente, aunque recuerda haberlo visto. Alguien sugiere imprimir otro con la misma fecha.</p><span class="label">Análisis</span><p>Fabricar un documento para llenar el vacío es falsear el expediente, con consecuencias disciplinarias y penales. Lo correcto es buscar el original, dejar constancia del faltante y reconstruir por el procedimiento oficial.</p><span class="label">Respuesta</span><div class="resp-correcta"><strong>✅ No se fabrica nada.</strong> Se deja constancia del faltante, se informa, se busca la fuente original y, si procede, se reconstruye de forma oficial y con autorización.</div></div></div>
'''

SEC[5] = '''  <span class="eyebrow">Sección 6 · Errores frecuentes</span>
  <h2 class="sec-title">⚠️ Errores que debe evitar</h2>
  <div class="box danger"><div class="box-title">❌ Error 1 — Decidir lo que solo apoya</div><p>Anticipar la devolución de un elemento, calificar la falta o resolver una discrepancia por iniciativa propia. <strong>Corrija:</strong> informe, documente y remita a la autoridad competente.</p></div>
  <div class="box danger"><div class="box-title">❌ Error 2 — Corregir borrando</div><p>Tachar, sustituir hojas o ajustar cifras para que «cuadren». <strong>Corrija:</strong> corrija agregando una nota fechada que conserve el dato original.</p></div>
  <div class="box danger"><div class="box-title">❌ Error 3 — Dejar novedades sin acta</div><p>Comentar de palabra un faltante, un daño o un precinto roto, sin registro. <strong>Corrija:</strong> toda novedad se documenta con fecha, hora, constancia de lo verificado y personas presentes.</p></div>
  <div class="box danger"><div class="box-title">❌ Error 4 — Ampliar el objeto de la delegación</div><p>Examinar un elemento que la delegación no cubre, o un contenido para el que se requiere autorización, porque «ya que estamos». <strong>Corrija:</strong> deje constancia de lo observado e informe; la ampliación se hace por escrito y la ordena el competente.</p></div>
  <div class="box danger"><div class="box-title">❌ Error 5 — Reabrir el embalaje fuera de un acto documentado</div><p>Abrir y volver a sellar para repetir una fotografía o verificar un dato. <strong>Corrija:</strong> toda apertura consta en acta, con el método y el nuevo número de precinto.</p></div>
  <div class="box danger"><div class="box-title">❌ Error 6 — Revelar o insinuar información reservada</div><p>Comentar una actuación o una denuncia con compañeros o terceros, o dar «pistas». <strong>Corrija:</strong> aplique la necesidad de conocer y dirija las solicitudes a los canales formales.</p></div>
  <div class="box danger"><div class="box-title">❌ Error 7 — Concluir en lugar de verificar</div><p>Escribir que hubo ocultamiento, pérdida o irregularidad, en vez de escribir lo contado y lo observado. <strong>Corrija:</strong> consigne el hecho; la calificación es del competente.</p></div>
  <div class="box danger"><div class="box-title">❌ Error 8 — No declarar conflictos de intereses</div><p>Continuar en una actuación donde tiene vínculos con el investigado «porque solo es la parte técnica». <strong>Corrija:</strong> declárelo por escrito y absténgase de intervenir.</p></div>
'''

SEC[6] = '''  <span class="eyebrow">Sección 7 · Tips</span>
  <h2 class="sec-title">💡 Trucos para dominar el tema</h2>
  <div class="box ok"><div class="box-title">✅ Tip 1 — La regla de los tres verbos</div><p>Verifique, documente, informe. Si una opción añade «decide», «autoriza», «califica» o «resuelve» a su cargo, desconfíe.</p></div>
  <div class="box ok"><div class="box-title">✅ Tip 2 — Agregar, nunca borrar</div><p>Si la pregunta habla de corregir un dato, la respuesta correcta conserva el original y suma una nota. Si la opción dice reemplazar, tachar o reimprimir, es distractor.</p></div>
  <div class="box ok"><div class="box-title">✅ Tip 3 — Asegurar no es examinar</div><p>La delegación de asegurar un elemento no habilita a revisar su contenido. En la prueba, la opción que «aprovecha» el estado del elemento para mirar algo más suele ser la incorrecta.</p></div>
  <div class="box ok"><div class="box-title">✅ Tip 4 — Entre «esperar» y «actuar solo», informar</div><p>Ante una novedad, la opción correcta casi siempre es documentar y reportar de inmediato: esperar deja correr el riesgo y actuar solo excede su función.</p></div>
  <div class="box ok"><div class="box-title">✅ Tip 5 — Inexistencia y nulidad no son lo mismo</div><p>Inexistencia por defecto de formalidades sustanciales (art. 158 de la Ley 1952); nulidad de pleno derecho por violación del debido proceso (art. 29 de la Constitución). La prueba intercambia una por la otra.</p></div>
  <div class="box ok"><div class="box-title">✅ Tip 6 — Reserva: ni confirmar ni desmentir</div><p>Ante preguntas de terceros sobre una actuación disciplinaria, no confirme, no desmienta y remita al canal formal. La reserva del art. 115 puede cubrir incluso su existencia.</p></div>
  <div class="box ok"><div class="box-title">✅ Tip 7 — La carpeta del futuro</div><p>Arme el expediente pensando en alguien que dentro de seis meses no estuvo en la diligencia: debe poder entenderlo todo sin preguntarle nada.</p></div>
'''

SEC[7] = '''  <span class="eyebrow">Sección 8 · Trampas</span>
  <h2 class="sec-title">🎭 Las trampas favoritas de la prueba</h2>
  <div class="trampa"><div class="trampa-q">«Si la cadena de custodia se rompe, el elemento queda automáticamente excluido de la actuación.»</div><div class="trampa-detail"><div class="t-row parece">"La custodia es un requisito, y sin requisito no hay prueba".</div><div class="t-row malo">Es trampa por absoluta: una ruptura no excluye de manera automática. Traslada la discusión a si puede acreditarse por otros medios que el elemento es el mismo y no se alteró.</div><div class="t-row bueno">Correcto: la ruptura se documenta y se pone en conocimiento del competente, que es quien valora su incidencia.</div></div></div>
  <div class="trampa"><div class="trampa-q">«Como el elemento no salió de mi vista y un compañero puede dar fe, no hace falta dejar constancia del embalaje que se abrió.»</div><div class="trampa-detail"><div class="t-row parece">"Si nadie lo manipuló, no hay nada que registrar".</div><div class="t-row malo">Es trampa: el testimonio de un compañero no reemplaza la constancia. Lo que no queda registrado en el momento, después es solo lo que alguien recuerda.</div><div class="t-row bueno">Correcto: constancia inmediata del incidente —qué pasó, cuándo, quién estaba, en qué estado quedó— y reporte por el canal.</div></div></div>
  <div class="trampa"><div class="trampa-q">«Si quien atiende se niega a firmar el acta, la diligencia debe repetirse.»</div><div class="trampa-detail"><div class="t-row parece">"Sin firma, el acta no tiene valor".</div><div class="t-row malo">Es trampa: la negativa se registra como constancia y el acta conserva sus efectos.</div><div class="t-row bueno">Correcto: constancia de la negativa, copia a quien atiende y cierre con las firmas de quienes practican la diligencia.</div></div></div>
  <div class="trampa"><div class="trampa-q">«El técnico puede ajustar el inventario para que coincida con el físico si la diferencia es pequeña.»</div><div class="trampa-detail"><div class="t-row parece">"Un error de una caja no justifica un lío".</div><div class="t-row malo">Es trampa: la diferencia, por pequeña que sea, se verifica y se documenta. Ajustar sin explicar convierte una posible pérdida en un error administrativo y compromete a quien ajusta.</div><div class="t-row bueno">Correcto: buscar, recontar, levantar acta de novedad e informar; el registro se corrige después con nota fechada.</div></div></div>
  <div class="trampa"><div class="trampa-q">«El informe técnico debe incluir la conclusión jurídica, porque el despacho la necesita para decidir.»</div><div class="trampa-detail"><div class="t-row parece">"Si el despacho lo pide, hay que dárselo".</div><div class="t-row malo">Es trampa: la peritación responde preguntas técnicas —qué muestra el elemento, con qué método y con qué certeza—, no jurídicas. Calificar la falta corresponde al competente.</div><div class="t-row bueno">Correcto: rendir el informe técnico completo, advertir por escrito que la calificación jurídica excede el objeto y dejar constancia de lo solicitado.</div></div></div>
'''

SEC[8] = '''  <span class="eyebrow">Sección 10 · Resumen</span>
  <h2 class="sec-title">📝 Resumen y glosario</h2>
  <div class="resumen">
    <div class="resumen-item"><h4>Su rol</h4><p>Apoyo técnico y administrativo: ejecuta, verifica, documenta e informa. No decide actos de fondo ni califica la falta.</p></div>
    <div class="resumen-item"><h4>Diligencias</h4><p>Con delegación escrita, identificación, actuación dentro del alcance y acta fiel. Negativa a firmar = constancia.</p></div>
    <div class="resumen-item"><h4>EMP y EF</h4><p>El elemento material probatorio prueba un hecho; la evidencia física es lo hallado y recolectado en el sitio. La custodia protege a los dos.</p></div>
    <div class="resumen-item"><h4>Las tres garantías</h4><p>Autenticidad (es lo que se dice), identidad (es el mismo) e integridad (no se alteró).</p></div>
    <div class="resumen-item"><h4>Inventario</h4><p>Delimitar, reconocer, definir la unidad, contar y describir, verificar, consolidar y firmar. Corregir agregando.</p></div>
    <div class="resumen-item"><h4>Custodia</h4><p>Rótulos, precintos, registro de cada traspaso, almacén de evidencias con acceso restringido y verificación periódica de existencias.</p></div>
    <div class="resumen-item"><h4>El precio de fallar</h4><p>Art. 158 de la Ley 1952: la prueba recaudada sin formalidades sustanciales se tiene por inexistente. Art. 29 de la Constitución: nulidad de pleno derecho si se violó el debido proceso.</p></div>
    <div class="resumen-item"><h4>Gestión documental</h4><p>Radicar, clasificar, foliar, describir y conservar según la TRD. Nada se retira ni se altera sin rastro.</p></div>
    <div class="resumen-item"><h4>Reserva</h4><p>Art. 115 de la Ley 1952: la actuación es reservada. Necesidad de conocer, ni confirmar ni desmentir, y declarar conflictos de intereses.</p></div>
  </div>
  <h3 style="font-family:'Source Serif 4',serif;color:var(--azul);margin:24px 0 8px;">Glosario</h3>
  <dl class="glosario">
    <dt>EMP</dt><dd>Elemento material probatorio: objeto, documento o registro que, por sí mismo o analizado, permite establecer un hecho relevante para la actuación.</dd>
    <dt>EF</dt><dd>Evidencia física: lo hallado y recolectado en el lugar de los hechos, vinculado a ellos, que requiere tratamiento técnico para no alterarse.</dd>
    <dt>Cadena de custodia</dt><dd>Conjunto de procedimientos que garantiza la autenticidad, la identidad y la integridad de un elemento desde su recolección hasta su valoración (arts. 254 a 266 de la Ley 906 de 2004).</dd>
    <dt>Rótulo</dt><dd>Identificación física, con número único, que individualiza el elemento sin lugar a confusión.</dd>
    <dt>Registro de cadena de custodia</dt><dd>Documento en el que consta cada traspaso del elemento, con fecha, hora, estado y firma de quien entrega y de quien recibe.</dd>
    <dt>Precinto</dt><dd>Sello numerado que cierra el embalaje y evidencia cualquier apertura posterior.</dd>
    <dt>Almacén de evidencias</dt><dd>Lugar con acceso restringido, ubicación asignada y registro de entradas y salidas donde se conservan los elementos asegurados.</dd>
    <dt>Custodio</dt><dd>Servidor o entidad que tiene el elemento bajo su guarda y responde por su conservación y entrega.</dd>
    <dt>Aseguramiento</dt><dd>Actuación instrumental que pone un elemento a disposición de la actuación para que pueda ser examinado y valorado. No es una decisión de fondo.</dd>
    <dt>Comisión</dt><dd>Art. 152 de la Ley 1952: el competente encarga a otro servidor o a una personería la práctica de una prueba determinada.</dd>
    <dt>Inexistencia de la prueba</dt><dd>Art. 158 de la Ley 1952: la prueba recaudada sin las formalidades sustanciales o con desconocimiento de derechos fundamentales se tendrá como inexistente.</dd>
    <dt>Discrepancia</dt><dd>Diferencia entre lo que debería haber y lo que hay; se detecta, se verifica, se documenta y se informa, sin atribuirle causa.</dd>
    <dt>Novedad</dt><dd>Hecho que altera el estado, la ubicación o la integridad de un elemento bajo custodia; se registra en acta.</dd>
    <dt>Foliación</dt><dd>Numeración consecutiva de las hojas útiles de un expediente.</dd>
    <dt>TRD</dt><dd>Tabla de Retención Documental: fija cuánto se conserva cada serie y su disposición final.</dd>
  </dl>
  <div class="box gold"><div class="box-title">💎 Para recordar</div><p>"<strong>Verificar, documentar, informar y custodiar.</strong> Corregir agregando, nunca borrando. Asegurar no es examinar. Lo reservado se queda reservado. <mark>Su trabajo es el cimiento de las decisiones de otros</mark>."</p></div>
'''

# Renumeración de los chips de módulo. Al dejar fuera dos módulos de la base e
# insertar uno nuevo, los números del marcado quedaban 1,2,3,3,4,6,7,8,9,11,12:
# con un duplicado y con saltos. Se renumeran en orden de aparición.
import re as _re
_c = _re.compile(r'(<span class="modulo-n">)(\d+)(</span>)')
_i = [0]
def _rn(_m):
    _i[0] += 1
    return _m.group(1) + str(_i[0]) + _m.group(3)
SEC[2] = _c.sub(_rn, SEC[2])


CIERRE = '''<div class="box gold">
    <div class="box-title">💡 Idea clave del día</div>
    <p>La cadena de custodia no acompaña al trabajo técnico: <strong>es la parte del trabajo técnico que permite que lo demás tenga valor</strong>. Quien decide el caso no estuvo en la diligencia; todo lo que podrá saber es lo que usted documentó. Por eso la regla que resuelve la familia entera de casos de este día es una sola: <mark>ante cualquier anomalía, documentar y poner en conocimiento; nunca reparar por cuenta propia</mark>. Corregir un registro, reembalar fuera de un acto documentado, refoliar o completar un dato de memoria son reparaciones silenciosas, y todas destruyen justamente lo que la custodia protege.</p>
  </div>
  <div class="box ok">
    <div class="box-title">🧠 Frase para recordar</div>
    <p>«Autenticidad, identidad e integridad: que es lo que digo, que es el mismo, que no se alteró. Y lo que no quede registrado en el momento, después es solo lo que alguien recuerda.»</p>
  </div>
  <div class="fuentes"><div class="fuentes-tag">📚 Fuentes oficiales para profundizar</div>
    <ul class="lista">
      <li><a href="https://cancilleria.gov.co/sites/default/files/Normograma/docs/ley_1952_2019_pr003.htm" target="_blank" rel="noopener">Ley 1952 de 2019, Título VI — Pruebas (arts. 147 a 158: aseguramiento, apoyo técnico e inexistencia)</a></li>
      <li><a href="https://funcionpublica.gov.co/eva/gestornormativo/norma.php?i=90324" target="_blank" rel="noopener">Ley 1952 de 2019 — Código General Disciplinario (arts. 115 y 116: reserva de la actuación y requisitos formales, con remisión a la Ley 600 de 2000 cuando la PGN ejerce policía judicial)</a></li>
      <li><a href="http://www.secretariasenado.gov.co/senado/basedoc/ley_0906_2004.html" target="_blank" rel="noopener">Ley 906 de 2004 — Código de Procedimiento Penal (arts. 200 a 216: policía judicial e informe ejecutivo; arts. 254 a 266: sistema de cadena de custodia)</a></li>
      <li><a href="https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=4125" target="_blank" rel="noopener">Constitución Política de Colombia — arts. 15, 28 y 29</a></li>
      <li><a href="https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=6543" target="_blank" rel="noopener">Decreto Ley 262 de 2000 — Estructura y funciones de la PGN (art. 10: la DNIE)</a></li>
      <li><a href="https://www.procuraduria.gov.co/" target="_blank" rel="noopener">Procuraduría General de la Nación — sitio oficial</a></li>
    </ul>
  </div>'''
SEC[2] = SEC[2].rstrip() + "\n\n  " + CIERRE + "\n"

QUIZ_INTRO = ('Responde estas 15 preguntas de juicio situacional, tipo prueba escrita de la PGN, sobre cadena de '
              'custodia y manejo de elementos materiales probatorios: recolección y rótulo, embalaje, registro de '
              'custodia, inventario, traslado y almacenamiento, discrepancias y novedades, registro fotográfico, '
              'evidencia digital y trazabilidad documental.')

P = [
 (1,
  'Usted recolecta un disco duro en una diligencia delegada. Al terminar, advierte que la bolsa de embalaje que llevaba no cierra bien y que el sello se despegó durante el traslado al vehículo. El elemento no salió de su vista en ningún momento y lo acompaña un compañero que puede dar fe de ello. Faltan veinte minutos para llegar a la Dirección y usted puede reembalarlo allí con material adecuado. El informe debe rendirse en tres días.',
  'El elemento no salió de su vista, su compañero puede dar fe, faltan veinte minutos para llegar a la Dirección y allí puede reembalarlo con material adecuado. ¿Cuál es la actuación correcta frente a esa novedad?',
  ['Reembalar el elemento al llegar a la Dirección y no mencionar el incidente, dado que el disco no salió de su vista y su compañero puede dar fe de que no hubo manipulación alguna.',
   'Dejar constancia escrita e inmediata del incidente —qué pasó, cuándo, quién estuvo presente, en qué estado quedó—, reembalar documentando el cambio e informarlo por el canal al competente.',
   'Devolver el disco duro a la dependencia de origen y solicitar una nueva delegación, porque un embalaje comprometido invalida de manera insubsanable la recolección ya practicada.',
   'Reembalar y anotar el cambio únicamente en su libreta de campo, para tener el dato disponible si alguien cuestiona la integridad del elemento durante la contradicción de la prueba.'],
  'Una novedad en el embalaje se documenta en el momento, con todos sus detalles, y se informa: así la integridad queda explicada en lugar de quedar en duda. El testimonio de un compañero no reemplaza la constancia.',
  'Callar el incidente deja un hueco que aparecerá en la contradicción; devolver el elemento renuncia a una recolección válida; y anotarlo solo en su libreta no lo incorpora al expediente.'),

 (3,
  'Al recibir un elemento para examinarlo, usted advierte que el rótulo tiene un número de identificación distinto al que figura en el registro de custodia que lo acompaña: uno termina en 47 y el otro en 41. El resto de los datos coincide. La dependencia dice que es «un error de digitación obvio» y que el elemento es sin duda el correcto. El examen técnico debe practicarse mañana. La discrepancia la advierte al recibir el elemento y el registro de custodia viene firmado por tres eslabones anteriores.',
  'Un número termina en 47 y el otro en 41, el resto de los datos coincide, el registro viene firmado por tres eslabones anteriores y el examen es mañana. ¿Qué corresponde hacer?',
  ['Practicar el examen y consignar en el informe que existía una discrepancia menor entre el rótulo y el registro, dejando que el competente valore su incidencia al decidir el fondo.',
   'Corregir el registro de custodia para que coincida con el rótulo, que es la identificación física del elemento y prevalece sobre cualquier documento que lo acompañe.',
   'Devolver el elemento sin practicar el examen, porque una discrepancia en la identificación rompe la cadena de custodia de forma insubsanable y lo inutiliza como prueba.',
   'No practicar el examen hasta aclarar la discrepancia, dejar constancia escrita de ambos números y de lo manifestado por la dependencia, e informarlo de inmediato al competente.'],
  'La identidad es una de las tres garantías de la custodia: si el rótulo y el registro no coinciden, no está acreditado que el elemento sea el mismo. Se documenta la discrepancia y se informa antes de manipularlo, no después.',
  'Examinar primero y mencionarlo después ya habría manipulado un elemento cuya identidad no está acreditada; corregir el registro de oído crea un documento falso; y devolverlo sin informar impide que el competente resuelva.'),

 (0,
  'Durante una diligencia usted debe recolectar doce documentos de distinta naturaleza y un dispositivo. El tiempo apremia porque la dependencia cierra. Un compañero propone embalar todo junto en una sola caja rotulada con un número y detallar el contenido después, en la Dirección, «porque así se gana una hora y el inventario queda igual de completo». Usted está solo con un compañero, la dependencia ya apagó las luces y el inventario todavía no se ha levantado.',
  'La dependencia ya apagó las luces, el inventario no se ha levantado, usted está solo con un compañero y le proponen embalar todo junto y detallarlo después en la Dirección. ¿Cuál es la actuación correcta?',
  ['Individualizar y rotular siempre cada elemento en el lugar, levantar el inventario allí mismo y dejar constancia de las condiciones en que se practicó la recolección.',
   'Embalar todo junto con un rótulo único y levantar el inventario detallado al llegar a la Dirección, dejando constancia de que se hizo así por el cierre de la dependencia.',
   'Recolectar solo el dispositivo, que es el elemento más relevante, y solicitar una nueva diligencia para los documentos cuando la dependencia esté disponible con más tiempo.',
   'Embalar todo junto, fotografiar el conjunto antes de cerrar la caja y usar esa fotografía como soporte del inventario que se levantará posteriormente en la Dirección.'],
  'La identidad se asegura individualizando en el lugar: un rótulo por elemento y el inventario levantado allí. Completarlo después abre precisamente el espacio para que se discuta qué entró y qué no en la caja.',
  'Un rótulo único para trece elementos impide acreditar la identidad de cada uno; una fotografía del conjunto no individualiza; y renunciar a los documentos pierde prueba que sí podía recolectarse.'),

 (2,
  'El elemento que usted recolectó debe quedar almacenado hasta que se practique el examen. El almacén de evidencia de la Dirección está lleno y el encargado propone guardarlo en un archivador de la oficina del grupo, que tiene llave y a la que acceden cuatro personas. El examen está programado para dentro de una semana y el elemento es un equipo de cómputo. El almacén de evidencia tiene lista de espera de tres días y el encargado insiste en que la solución es provisional.',
  'El almacén de evidencia está lleno con lista de espera de tres días, el examen es dentro de una semana y el encargado propone un archivador de oficina al que acceden cuatro personas. ¿Cuál es la actuación correcta?',
  ['Aceptar la solución propuesta y anotar en el registro de custodia que el elemento quedó en el archivador de la oficina, con lo que la trazabilidad queda formalmente documentada.',
   'Llevar el equipo a su propio puesto de trabajo y custodiarlo personalmente hasta el examen, de modo que una sola persona responda por él durante toda la semana.',
   'Dejar constancia del problema de capacidad, informarlo por el canal y pedir instrucción, y no disponer por cuenta propia una ubicación que no garantiza acceso restringido ni trazabilidad.',
   'Practicar el examen de inmediato, aunque no estaba programado, para no tener que almacenar el equipo y eliminar así el riesgo que el almacenamiento prolongado representa.'],
  'La integridad depende de las condiciones de almacenamiento y del acceso restringido. Un archivador al que acceden cuatro personas no las garantiza. Lo que corresponde es informar el problema y pedir instrucción, no improvisar una ubicación.',
  'Anotar la ubicación no suple la falta de condiciones; custodiarlo personalmente lo hace responsable de algo que la entidad debe garantizar; y adelantar el examen altera una programación que no le corresponde cambiar.'),

 (1,
  'Usted entrega un elemento a otro servidor para que lo traslade al laboratorio. Él tiene prisa, le dice que firma el registro de custodia «cuando vuelva» y se lleva el elemento. Usted conserva su copia del registro sin la firma de recepción. El laboratorio confirma por teléfono que el elemento llegó bien. El laboratorio queda en otra sede y usted no verá de nuevo a ese servidor hasta la próxima semana. Usted debe rendir el informe técnico el viernes y el elemento es clave para el resultado.',
  'El servidor se llevó el elemento sin firmar la recepción, el laboratorio confirmó por teléfono que llegó bien, usted no lo verá hasta la próxima semana y el informe se rinde el viernes. ¿Qué debe hacer?',
  ['Nada adicional: la confirmación telefónica del laboratorio acredita que el elemento llegó y que el traslado se cumplió sin novedades durante el trayecto.',
   'Dejar constancia escrita de que el elemento se entregó sin la firma de recepción, identificando a quién, cuándo y en qué estado, e informarlo por el canal al competente.',
   'Firmar usted mismo la casilla de recepción indicando el nombre del servidor que se llevó el elemento, para que el registro de custodia quede completo y sin espacios en blanco.',
   'Esperar a que el servidor regrese y firme la casilla con la fecha de hoy, de modo que el registro quede cerrado antes de que termine la jornada y sin constancias adicionales.'],
  'Un eslabón sin firma es un eslabón sin acreditar. Lo que protege la cadena es dejar constancia de lo que efectivamente ocurrió —a quién, cuándo, en qué estado— e informarlo, no completar el registro después como si hubiera ocurrido de otro modo.',
  'La confirmación telefónica no acredita la entrega; firmar por otro falsifica el registro; y hacerlo firmar después con la fecha de hoy consigna como presente un acto que ya pasó.'),

 (3,
  'En una diligencia usted toma fotografías de un elemento antes de recolectarlo. Al revisarlas en la Dirección, advierte que tres salieron desenfocadas y que no se distingue el detalle que justificaba el registro fotográfico. El elemento ya está embalado y sellado, con su rótulo, y el examen está programado para mañana. Usted conserva la tarjeta de memoria con todas las imágenes y el embalaje está sellado desde la diligencia de ayer.',
  'Tres fotografías salieron desenfocadas y no se distingue el detalle que justificaba el registro, el elemento ya está sellado desde ayer y el examen es mañana. ¿Cuál es la actuación correcta?',
  ['Abrir el embalaje, repetir las fotografías y volver a sellar, dejando el registro fotográfico completo antes de que el examen técnico se practique al día siguiente.',
   'Usar fotografías de un elemento similar tomadas en otra diligencia, señalando en el informe que son ilustrativas del tipo de detalle que se pretendía registrar.',
   'No mencionar el problema, dado que el elemento está correctamente embalado y rotulado y el examen técnico permitirá documentar el detalle con mejor calidad que una fotografía.',
   'Dejar constancia de la limitación del registro fotográfico, conservar las imágenes tal como salieron y documentar el detalle durante el examen, con el embalaje abierto bajo registro.'],
  'El registro fotográfico documenta el estado previo; si salió deficiente, eso se declara. Abrir el embalaje fuera de un acto documentado rompe la integridad: el detalle se documenta en el examen, que sí es un acto registrado.',
  'Reabrir y resellar por fuera de un acto documentado compromete la integridad; usar fotos de otro elemento es sustituir material probatorio; y callar la limitación deja al competente creyendo que hay un registro que no existe.'),

 (2,
  'Le entregan un teléfono móvil encendido y con la pantalla desbloqueada, hallado durante una diligencia. El despacho quiere saber si contiene unas comunicaciones concretas. Un compañero le dice que revise el contenido ahora, «aprovechando que está desbloqueado, porque si se bloquea ya no se podrá entrar». No hay autorización para examinar comunicaciones y su delegación se refiere a asegurar el dispositivo. Hay otras personas presentes en el lugar, el acta sigue abierta y el despacho espera el informe para el viernes.',
  'El teléfono está encendido y desbloqueado, su delegación se refiere solo a asegurarlo, no hay autorización para examinar comunicaciones, hay otras personas presentes y el acta sigue abierta. ¿Qué corresponde hacer?',
  ['Revisar el contenido aprovechando el estado del dispositivo y documentar con precisión lo hallado, dado que la delegación de asegurar comprende verificar qué es lo que se asegura.',
   'Fotografiar las pantallas visibles sin navegar por el dispositivo, de modo que quede registro del contenido a la vista sin que ello constituya un examen de las comunicaciones.',
   'Asegurar el dispositivo conforme a lo delegado, documentando el estado en que se halló, sin examinar su contenido, e informar la situación al competente para que disponga.',
   'Apagar el dispositivo de inmediato para preservar la batería y la integridad de la información, y consignarlo en el acta como medida técnica de aseguramiento del elemento.'],
  'Asegurar no es examinar. El contenido de las comunicaciones está protegido por el art. 15 de la Constitución y requiere la autorización que la ley prevea: se asegura, se documenta el estado en que se halló y decide el competente.',
  'Revisar o fotografiar pantallas es acceder al contenido sin autorización; y apagar el dispositivo por decisión propia puede alterar su estado: esa decisión técnica se consulta, no se improvisa.'),

 (0,
  'Al levantar el inventario de los elementos recolectados, usted advierte que el número de folios de un expediente no coincide con la foliación que trae: el documento dice 212 folios y usted cuenta 209. La dependencia que lo entrega no sabe explicarlo. La diligencia está por cerrarse y hay cinco personas presentes. Es su primera diligencia en esa dependencia y nadie allí recuerda quién folió el expediente ni cuándo. El despacho espera el inventario esta misma tarde para evaluar el expediente.',
  'El documento dice 212 folios y usted cuenta 209, nadie en la dependencia recuerda quién folió el expediente, hay cinco personas presentes y el despacho espera el inventario esta tarde. ¿Cuál es la actuación correcta?',
  ['Consignar en el acta la discrepancia exacta —lo que dice la foliación y lo que arroja el conteo—, dejar constancia de lo manifestado por la dependencia y hacerla firmar por los presentes.',
   'Refoliar el expediente con el número real de folios antes de recolectarlo, de modo que el inventario y el documento queden coherentes al momento de ingresar a custodia.',
   'Recolectar el expediente consignando el número que trae la foliación, por ser el dato oficial, y verificar el conteo con más calma en la Dirección antes de rendir el informe.',
   'No recolectar el expediente y solicitar a la dependencia que aclare previamente la diferencia, dejando constancia de que la recolección quedó pendiente de esa aclaración.'],
  'Una discrepancia documental se consigna exactamente como aparece, con los dos datos, lo manifestado y la firma de los presentes. Esa constancia es lo que después permite explicar la diferencia en lugar de que aparezca como una pérdida.',
  'Refoliar altera un documento ajeno; consignar solo el dato oficial oculta la diferencia que usted detectó; y dejar de recolectar pierde el elemento y deja la discrepancia sin registro.'),

 (1,
  'Usted practica el examen técnico de un elemento y debe abrir el embalaje sellado. Está solo en el laboratorio de la Dirección y el procedimiento no exige la presencia de un segundo servidor. El examen durará dos días y el elemento quedará en el laboratorio esa noche. Es la primera vez que practica un examen que se extiende más de una jornada y el laboratorio queda cerrado con llave. Nadie más del grupo está en la sede a esa hora y el procedimiento no prevé el caso.',
  'Está solo en el laboratorio, el procedimiento no exige un segundo servidor ni prevé el examen de dos días, el elemento quedará allí esa noche y nadie más está en la sede. ¿Qué debe documentar?',
  ['Basta consignar el resultado del examen en el informe técnico, ya que la apertura del embalaje es un acto interno del procedimiento que no modifica la cadena de custodia del elemento.',
   'La apertura con fecha y hora, el estado del sello y del embalaje al abrirlo, lo que se hizo, y las condiciones en que quedó el elemento durante la noche, con el nuevo sellado.',
   'Únicamente la fecha de apertura y la de cierre del examen, porque el detalle del estado del embalaje corresponde al momento de la recolección y no al de la práctica de la prueba.',
   'La apertura y el resultado, omitiendo las condiciones de permanencia nocturna, ya que el elemento permaneció dentro de las instalaciones de la Dirección bajo seguridad institucional.'],
  'Cada manipulación es un eslabón: la apertura, el estado del sello al abrirlo, lo que se hizo y las condiciones en que quedó. Que el elemento permanezca dentro de la entidad no suspende el registro.',
  'Ni la apertura es un acto interno sin consecuencias, ni basta la fecha, ni la seguridad institucional reemplaza la constancia de las condiciones de permanencia.'),

 (3,
  'El competente ordena devolver a la dependencia de origen unos elementos ya examinados. Al prepararlos, usted advierte que uno de ellos presenta un deterioro que no existía al recolectarlo: una carpeta tiene la cubierta doblada. El examen no explica ese deterioro y no afecta el contenido ni el resultado consignado. La orden de devolución llegó por escrito esta mañana y usted conserva el acta de recolección con el estado inicial.',
  'El deterioro no existía al recolectar, el examen no lo explica y no afecta el resultado, usted conserva el acta de recolección con el estado inicial y la orden de devolución llegó esta mañana. ¿Cuál es la actuación correcta?',
  ['Devolverlo sin mencionarlo, dado que el deterioro es puramente externo, no afecta el contenido y no incide en el resultado técnico que ya fue consignado en el informe.',
   'Corregir el deterioro en lo posible antes de la devolución, de modo que el elemento regrese a la dependencia en condiciones equivalentes a las de su recolección.',
   'Suspender la devolución hasta establecer quién causó el deterioro, para que la entrega no se haga sin que esa responsabilidad quede previamente determinada en el expediente.',
   'Dejar constancia escrita del deterioro, compararlo con el estado registrado al recolectar, informarlo por el canal y hacerlo constar en el acta de devolución.'],
  'La integridad se acredita comparando el estado registrado al recolectar con el estado al devolver. Un cambio, por menor que sea, se documenta: ocultarlo es exactamente lo que después hace dudar de todo el resto del registro.',
  'Callar un deterioro mina la credibilidad de la custodia completa; corregirlo altera el elemento; y suspender la devolución para determinar responsables es una decisión que no le corresponde.'),

 (2,
  'La dependencia que solicitó el apoyo le pide que le entregue directamente los elementos ya examinados, sin pasar por el procedimiento de egreso de la Dirección, porque los necesita para una diligencia de mañana. Le dice que firma lo que haga falta y que así se ahorra un día. Usted tiene el informe listo y los elementos embalados y rotulados. La diligencia de la dependencia es a primera hora de mañana y el procedimiento de egreso toma un día hábil.',
  'La diligencia de la dependencia es a primera hora de mañana, el procedimiento de egreso toma un día hábil y le ofrecen firmar lo que haga falta para ahorrarlo. ¿Qué corresponde hacer?',
  ['Entregarlos contra firma en ese momento y registrar el egreso en el sistema al día siguiente, de modo que la urgencia se atienda sin que la trazabilidad se pierda definitivamente.',
   'Negarse a entregarlos y no dejar registro de la solicitud, porque una petición que se aparta del procedimiento no debería quedar documentada en el expediente de la actuación.',
   'Tramitar el egreso conforme al procedimiento, informar la urgencia por el canal para que se priorice, y dejar constancia de la solicitud recibida y de cómo se atendió.',
   'Entregar copia del informe técnico de inmediato y retener los elementos hasta completar el egreso, de modo que el despacho tenga el resultado aunque no tenga aún el material.'],
  'El procedimiento de egreso es lo que mantiene la trazabilidad: no se invierte el orden y se registra después. La urgencia real se atiende priorizando el trámite, no saltándoselo, y la solicitud se deja documentada.',
  'Entregar primero y registrar después deja un intervalo sin trazabilidad; negarse sin registrar borra la solicitud del expediente; y entregar solo el informe no resuelve la necesidad planteada ni tramita el egreso.'),

 (1,
  'Durante el traslado de unos elementos, el vehículo de la Dirección sufre una avería y usted debe esperar dos horas en la vía. Los elementos permanecen en el baúl, sellados, y usted no se separa del vehículo. Al llegar, todo está en orden aparente y nadie pregunta por el retraso. Usted viajaba solo con el conductor y la avería ocurrió en una vía con tránsito, a la vista de otros vehículos. Los elementos deben entregarse hoy mismo al almacén de evidencia de la Dirección.',
  'Los elementos permanecieron sellados en el baúl, usted no se separó del vehículo, la avería ocurrió a la vista de otros vehículos y nadie pregunta por el retraso. ¿Debe documentarlo y cómo?',
  ['No: los elementos permanecieron sellados y bajo su control durante todo el tiempo, de modo que la cadena no sufrió interrupción alguna que deba quedar registrada.',
   'Sí: debe dejar siempre constancia del tiempo, el lugar, la causa y las condiciones en que permanecieron los elementos, e informarlo, aunque no haya indicio de alteración alguna.',
   'Solo si al llegar se advierte alguna alteración en el estado de los elementos o en los sellos, porque de lo contrario se estaría documentando un hecho sin ninguna consecuencia.',
   'Solo en su libreta de campo, para tener el dato disponible si el retraso llegara a ser cuestionado durante la contradicción de la prueba en el proceso disciplinario.'],
  'La trazabilidad documenta el recorrido completo, no solo los incidentes con consecuencias visibles. Un intervalo no explicado es, después, un espacio para la duda; un intervalo explicado es simplemente un hecho registrado.',
  'Que no haya indicio de alteración no releva de documentar el intervalo; condicionar la constancia a que algo se note invierte la lógica de la custodia; y la libreta personal no es el expediente.'),

 (0,
  'Un compañero le comenta que, en su grupo, el registro de custodia se diligencia al final de la jornada «de corrido», con todos los movimientos del día, porque hacerlo en el momento de cada traspaso «retrasa mucho las diligencias». Le propone que usted haga lo mismo para no quedarse atrás con la carga de trabajo asignada. Su grupo tiene cuatro apoyos simultáneos esta semana y nadie ha observado nunca esa práctica en la dependencia.',
  'Su grupo tiene cuatro apoyos simultáneos esta semana, nadie ha observado nunca esa práctica en la dependencia y el compañero le propone diligenciar el registro al final de la jornada. ¿Cuál es la precisión correcta?',
  ['El registro se diligencia siempre en el momento de cada traspaso: hacerlo después, de memoria, convierte el documento en una reconstrucción y le quita el valor que justifica su existencia.',
   'Es admisible si al final de la jornada se consignan todos los movimientos con sus horas reales, ya que lo relevante es que la información quede completa y no cuándo se escribe.',
   'Es admisible cuando la carga de trabajo lo justifica, siempre que se deje constancia de que el registro se diligenció de manera diferida por razones operativas de la dependencia.',
   'Es indiferente: lo que acredita la custodia es el rótulo del elemento y no el registro, que cumple una función meramente administrativa de control interno de la dependencia.'],
  'Un registro diligenciado después, de memoria, es una reconstrucción: deja de acreditar lo que ocurrió y pasa a afirmar lo que alguien recuerda. El valor del registro está, precisamente, en su simultaneidad con el hecho.',
  'Ni la integridad posterior de la información, ni la carga de trabajo, ni el rótulo suplen la simultaneidad del registro: es lo que lo hace un documento de custodia y no una memoria.'),

 (3,
  'Le piden apoyar una diligencia donde se recolectarán elementos de los que usted no conoce el tratamiento técnico adecuado: son de una naturaleza que nunca ha manipulado y sabe que un manejo incorrecto puede alterarlos de modo irreversible. En el grupo nadie más está disponible y la diligencia es mañana. Es su primer mes en la Dirección y el jefe dio por sentado que usted podía asumir la diligencia sin dificultad. La dependencia ya confirmó la diligencia y no hay margen para reprogramarla esta semana.',
  'Es su primer mes, el jefe dio por sentado que usted podía asumirla, la dependencia ya confirmó la diligencia de mañana, nadie más está disponible y un manejo incorrecto alteraría los elementos de modo irreversible. ¿Cuál es la conducta correcta?',
  ['Practicarla aplicando el procedimiento general de recolección, que es común a cualquier tipo de elemento, y consignar en el acta que era la primera vez que manipulaba ese material.',
   'Practicarla y pedir después a un compañero con experiencia que revise el estado del elemento, de modo que un eventual error de manipulación pueda detectarse antes del examen.',
   'Negarse a participar y dejar constancia de que no domina el tratamiento técnico, para que la responsabilidad por el aplazamiento recaiga en quien programó la diligencia.',
   'Informar por escrito la limitación y el riesgo de alteración irreversible, pedir acompañamiento o apoyo especializado, y dejar constancia de la situación antes de la diligencia.'],
  'Reconocer el límite de la propia competencia técnica es lo que protege el elemento, que no se recupera. Se informa por escrito el riesgo y se pide acompañamiento: ni se asume el riesgo en silencio ni se declina sin encauzar.',
  'El procedimiento general no cubre un tratamiento especializado; una revisión posterior no repara una alteración irreversible; y negarse sin pedir apoyo traslada el problema sin resolverlo.'),

 (2,
  'Faltan seis días para la prueba escrita. En los simulacros de este bloque usted acierta cuando la pregunta describe un error evidente, pero falla cuando las opciones proponen soluciones que «arreglan» el problema: corregir un registro, reembalar, refoliar, completar un dato que se conoce. Su registro muestra ese patrón en cinco de los últimos ocho casos. Lleva un registro de los simulacros resueltos y puede ver exactamente qué opción eligió cada vez que falló.',
  'Su registro muestra ese patrón en cinco de los últimos ocho casos: falla cuando las opciones proponen arreglar el problema —corregir un registro, reembalar, refoliar, completar un dato—. ¿Cuál es la mejor manera de corregirlo?',
  ['Memorizar los pasos del procedimiento de cadena de custodia en orden, porque conocer la secuencia completa permite identificar enseguida cuál de ellos se omitió en cada caso planteado.',
   'Resolver más simulacros de este bloque hasta que la intuición mejore, dejando el repaso del procedimiento para los últimos días antes de presentar la prueba escrita.',
   'Aplicar una regla única: ante cualquier anomalía, lo que corresponde es documentarla y ponerla en conocimiento, nunca repararla por cuenta propia. La reparación silenciosa siempre es el distractor.',
   'Concentrarse en los casos de evidencia digital, que son los que más preguntas generan hoy, y repasar el resto del procedimiento con el checklist del final de esta guía.'],
  'Todas esas opciones —corregir, reembalar, refoliar, completar— comparten la misma falla: reparan en silencio un hecho que debía quedar registrado. La regla «documentar y poner en conocimiento, nunca reparar por cuenta propia» resuelve la familia entera.',
  'Memorizar la secuencia no evita caer en la reparación silenciosa, que suena correcta; repetir simulacros sin cambiar el criterio repite el error; y concentrarse en un solo tipo de elemento deja fuera la mayoría de los casos.'),
]
