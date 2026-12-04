# -*- coding: utf-8 -*-
"""Día 10 · Constitución Política aplicada a la función pública y al empleo."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _brenda import base, meta
from _lib import aplicar_todas as _ap
from _regimen import TODAS as _REGIMEN

META = meta(
    codigo='FUN-CONST-4TC17B-01',
    archivo='FUN-CONST-4TC17B-01-constitucion-aplicada-funcion-publica.html',
    dia=12,
    dias=23,
    titulo_doc='Constitución Política aplicada a la función pública y al empleo',
    h1='Constitución Política<br>aplicada a la función pública y al empleo',
    kicker='Día 12 · Conocimiento específico',
    sub='La <strong>Constitución Política</strong> es el primero de los conocimientos específicos que exige el formato de la Convocatoria 285-2026, y no se pregunta en abstracto: se pregunta aplicada a tu cargo. Hoy verás los <strong>derechos fundamentales</strong> que tocan tu trabajo —petición, debido proceso, habeas data, igualdad, intimidad—, los <strong>mecanismos de protección</strong> y cuándo procede cada uno, el régimen constitucional de la <strong>función pública</strong> (arts. 122 a 131): la carrera como regla general, la responsabilidad de los servidores, las inhabilidades e incompatibilidades, y el fundamento del <strong>régimen especial de la PGN</strong> en los artículos 275 a 284.',
    badges=['⏱ 100-120 min', '📜 Constitución', '📖 Específico'],
    fmeta='Constitución Política aplicada a la función pública y al empleo (Constitución Política y Decreto Ley 262 de 2000)',
    alerta='Constitución Política aplicada a la función pública y al empleo',
)

MOD_PGN = '''
      <div class="modulo-head"><div class="modulo-n">★</div><h3>Los artículos que fundan tu cargo y tu concurso</h3></div>
      <div class="b-texto">
        <p>Cierra el día con los artículos que explican por qué la Procuraduría funciona como funciona y por qué la convocatoria que estás presentando existe. No son datos sueltos: son la base de la que cuelga todo lo demás del curso.</p>
        <div class="tabla-wrap"><table>
          <thead><tr><th>Artículo</th><th>Qué dispone</th><th>Por qué te importa</th></tr></thead>
          <tbody>
            <tr><td><strong>113</strong></td><td>Además de las tres ramas del poder, hay <strong>órganos autónomos e independientes</strong> para el cumplimiento de las demás funciones del Estado, que colaboran armónicamente.</td><td>La PGN no está dentro de ninguna rama: es un órgano de control autónomo.</td></tr>
            <tr><td><strong>117</strong></td><td>El <strong>Ministerio Público</strong> y la Contraloría General son los <strong>órganos de control</strong>.</td><td>Ubica a la Procuraduría en el mapa institucional.</td></tr>
            <tr><td><strong>118</strong></td><td>El Ministerio Público lo ejercen el <strong>Procurador General</strong>, el <strong>Defensor del Pueblo</strong>, los procuradores delegados, los personeros y los demás funcionarios que determine la ley.</td><td>Ministerio Público no es solo la PGN.</td></tr>
            <tr><td><strong>125</strong></td><td>Los empleos en los órganos del Estado son de <strong>carrera</strong>, salvo los de elección popular, los de <strong>libre nombramiento y remoción</strong>, los de trabajadores oficiales y los demás que determine la ley. El ingreso y el ascenso se hacen <strong>por mérito</strong>.</td><td>Es el fundamento del concurso al que te presentas.</td></tr>
            <tr><td><strong>130</strong></td><td>Habrá una <strong>Comisión Nacional del Servicio Civil</strong> responsable de la administración y vigilancia de las carreras de los servidores públicos, <strong>excepción hecha de las que tengan carácter especial</strong>.</td><td>Ahí está, con todas las letras, por qué la CNSC no administra el concurso de la PGN.</td></tr>
            <tr><td><strong>275</strong></td><td>El <strong>Procurador General</strong> es el supremo director del Ministerio Público.</td><td>Encabeza la línea de la que depende la Secretaría General y, bajo ella, tu dependencia.</td></tr>
            <tr><td><strong>277</strong></td><td>Funciones del Procurador General: vigilar el cumplimiento de la Constitución y la ley, proteger los derechos humanos, defender los intereses de la sociedad y del ambiente, vigilar la conducta oficial y ejercer <strong>preferentemente el poder disciplinario</strong>, entre otras.</td><td>Son las funciones misionales que tu trabajo de soporte hace posibles.</td></tr>
            <tr><td><strong>279</strong></td><td>La ley determinará lo relativo a la estructura y al funcionamiento de la Procuraduría, y regulará lo atinente al <strong>ingreso y concurso de méritos y al retiro</strong> del servicio, a las inhabilidades, incompatibilidades, denominación, calidades, remuneración y <strong>régimen disciplinario de todos los funcionarios</strong> del Ministerio Público.</td><td><strong>Este es el artículo que funda la carrera especial de la PGN</strong>, desarrollada por los Decretos Ley 262, 263 y 264 de 2000.</td></tr>
            <tr><td><strong>281</strong></td><td>El <strong>Defensor del Pueblo ejercerá sus funciones de manera autónoma</strong>. Será elegido por la <strong>Cámara de Representantes</strong> para un período institucional de cuatro años, de terna elaborada por el Presidente de la República.</td><td>Ojo: la antigua fórmula de la «suprema dirección del Procurador» fue <strong>derogada</strong> por el Acto Legislativo 02 de 2015.</td></tr>
          </tbody>
        </table></div>
        <div class="ojo"><b>Ojo en la prueba:</b> dos trampas clásicas. La primera, el <mark>artículo 130</mark>: la CNSC administra las carreras «excepción hecha de las que tengan carácter especial», y la de la PGN es especial por el artículo 279. La segunda, el <mark>artículo 281</mark>: muchos materiales todavía repiten que el Defensor del Pueblo actúa «bajo la suprema dirección del Procurador General». Esa fórmula fue <strong>derogada por el Acto Legislativo 02 de 2015</strong>: hoy el Defensor ejerce sus funciones de manera <strong>autónoma</strong> y lo elige la <strong>Cámara de Representantes</strong>. Si una opción dice lo contrario, está desactualizada.</div>
        <div class="practica">
          <div class="practica-head">🗂️ En la práctica</div>
          <div class="practica-body">
            <p>Un aspirante le dice en el punto de atención que va a demandar la convocatoria «porque no la expidió la CNSC, como manda la Constitución». Usted puede responderle con el texto en la mano: el <strong>artículo 130</strong> excluye expresamente de la competencia de la CNSC las carreras <strong>de carácter especial</strong>, y el <strong>artículo 279</strong> ordena que sea la ley la que regule el ingreso y el concurso de méritos en el Ministerio Público, lo que hicieron los Decretos Ley 262, 263 y 264 de 2000. No es una irregularidad: es el diseño constitucional. Usted orienta, radica lo que él quiera presentar y deja constancia.</p>
          </div>
        </div>
        <div class="acordeon">
          <details class="acc"><summary>🔎 ¿Por qué la PGN tiene carrera especial y no se rige por la Ley 909?</summary><div class="acc-body"><p>Porque la propia Constitución lo quiso así. El <strong>artículo 130</strong> crea la Comisión Nacional del Servicio Civil y le entrega la administración y vigilancia de las carreras de los servidores públicos, pero con una salvedad expresa: <em>«excepción hecha de las que tengan carácter especial»</em>. Y el <strong>artículo 279</strong> ordena que sea la ley la que regule el ingreso, el concurso de méritos y el retiro en el Ministerio Público. Esa ley son los <strong>Decretos Ley 262, 263 y 264 de 2000</strong>, expedidos en ejercicio de facultades extraordinarias. De modo que la carrera especial de la PGN no es una excepción conseguida por la entidad: es el diseño que la Constitución previó para ella.</p></div></details>
          <details class="acc"><summary>🔎 ¿La Procuraduría es «el Ministerio Público»?</summary><div class="acc-body"><p>No exactamente, y la prueba juega con eso. El <strong>artículo 118</strong> dice que el Ministerio Público <strong>lo ejercen</strong> el Procurador General, el <strong>Defensor del Pueblo</strong>, los procuradores delegados y los agentes del Ministerio Público ante las autoridades jurisdiccionales, los <strong>personeros municipales</strong> y los demás funcionarios que determine la ley. Es decir: el Ministerio Público es una <strong>función</strong> que varios órganos y funcionarios ejercen, y la Procuraduría es el principal de ellos, pero no el único. Desde el Acto Legislativo 02 de 2015, además, el Defensor del Pueblo la ejerce de manera <strong>autónoma</strong>.</p></div></details>
          <details class="acc"><summary>🔎 ¿Qué significa que el poder disciplinario del Procurador sea «preferente»?</summary><div class="acc-body"><p>Que la Procuraduría puede <strong>desplazar</strong> a la oficina de control interno disciplinario de cualquier entidad y asumir directamente la investigación, en cualquier momento del proceso. No es que sea la única que puede investigar: las entidades conservan su control interno disciplinario. Lo que el artículo 277 le da al Procurador es la facultad de <strong>preferir</strong> su propia actuación sobre la de ellas cuando lo estime necesario, atrayendo el caso hacia sí. Es una de las preguntas más frecuentes sobre las funciones misionales de la entidad.</p></div></details>
        </div>
        <div class="box info"><div class="box-title">🧭 Síntesis del módulo</div><p><strong>Síntesis del módulo:</strong> la Constitución ubica a la PGN como <strong>órgano de control autónomo</strong> (arts. 113 y 117), hace de la <strong>carrera la regla general</strong> y del <strong>mérito</strong> el criterio de ingreso y ascenso (art. 125), crea la CNSC pero <strong>excluye de su competencia las carreras especiales</strong> (art. 130), y en el <strong>artículo 279</strong> ordena que la ley regule el ingreso, el concurso y el retiro en el Ministerio Público: ese es el fundamento de los Decretos Ley 262, 263 y 264 de 2000 y, por tanto, de la Convocatoria 285-2026.</p></div>
      </div>
'''

SEC = base('guias/FUN-CONST-DIAN-GHI-01-constitucion-aplicada-cargo.html', MOD_PGN, aviso=False)

SEC = _ap(SEC, _REGIMEN, estricto=False)   # carrera especial PGN, no CNSC

QUIZ_INTRO = ('Responde estas 15 preguntas de juicio situacional, tipo prueba escrita de la PGN, sobre los derechos '
              'fundamentales que tocan tu trabajo, sus mecanismos de protección y el régimen constitucional de la '
              'función pública. Varias se resuelven recordando los artículos 125, 130 y 279.')

P = [
 (2,
  'Un aspirante llega al punto de atención muy molesto y anuncia que va a demandar la Convocatoria 285-2026 «porque no la expidió la Comisión Nacional del Servicio Civil, como manda la Constitución». Añade que un abogado le dijo que todo concurso del Estado debe ser administrado por la CNSC y que, por tanto, el de la Procuraduría es irregular desde su origen. Pide que usted le confirme por escrito que la entidad reconoce el error y pregunta a quién debe dirigir su reclamación si no.',
  '¿Cuál es la orientación correcta?',
  ['Confirmarle que la convocatoria debió ser expedida por la CNSC y orientarlo para que presente su reclamación ante ese organismo, que es el competente para administrar y vigilar las carreras.',
   'Explicarle que la Constitución no se ocupa de los concursos de los órganos de control y que esa materia depende por completo de lo que cada entidad decida reglamentar internamente.',
   'Explicarle que el artículo 130 excluye de la CNSC las carreras de carácter especial y que el 279 ordena que la ley regule el concurso en el Ministerio Público, radicar lo que él presente y dejar constancia.',
   'Negarse a dar cualquier orientación sobre el punto porque se trata de un asunto jurídico, y remitirlo directamente a la oficina jurídica para que allí le expliquen el fundamento de la convocatoria.'],
  'Correcto. El <strong>artículo 130</strong> crea la CNSC pero excluye expresamente las carreras «que tengan carácter especial», y el <strong>artículo 279</strong> ordena que la ley regule el ingreso y el concurso de méritos en el Ministerio Público: eso hicieron los Decretos Ley 262, 263 y 264 de 2000. No hay irregularidad. Y usted orienta, radica y deja constancia.',
  'Confirmar un error que no existe compromete a la entidad y desorienta al aspirante. Decir que la Constitución no se ocupa del tema es falso. Y negarse a orientar en algo que usted sí puede explicar incumple el deber de atención.'),

 (1,
  'Una persona presenta una acción de tutela porque la entidad no le respondió una petición radicada hace cuatro meses. El jefe le pide a usted que prepare la información para la respuesta judicial y, de paso, pregunta si la tutela «era la vía correcta» o si la persona debió demandar. Un compañero sostiene que la tutela nunca procede contra una entidad del Estado cuando existen otros medios de defensa judicial.',
  '¿Qué debe precisar sobre el mecanismo?',
  ['La persona debió acudir al medio de control de nulidad y restablecimiento del derecho, porque la falta de respuesta configura un acto ficto que solo puede discutirse ante la jurisdicción contenciosa.',
   'La tutela es procedente: el derecho de petición es un derecho fundamental y su desconocimiento se protege por esa vía, sin perjuicio de que la entidad siga obligada a responder de fondo.',
   'La tutela es improcedente porque existe el silencio administrativo negativo, que es el mecanismo que el ordenamiento previó para los casos en que la administración no responde a tiempo.',
   'La tutela solo sería procedente si la persona acreditara un perjuicio irremediable derivado de la falta de respuesta, y la simple demora no constituye por sí sola ese tipo de perjuicio.'],
  'Correcto. El <strong>derecho de petición</strong> es fundamental (art. 23) y su vulneración se protege por <strong>tutela</strong>: esa es precisamente la vía. El silencio administrativo abre otras puertas, pero no sustituye el derecho a obtener una respuesta de fondo, que la entidad sigue debiendo.',
  'La nulidad y restablecimiento sirve para discutir el contenido de una decisión, no para obtener la respuesta que nunca llegó. Y exigir un perjuicio irremediable le añade a la tutela un requisito que aquí no opera: el derecho vulnerado es fundamental por sí mismo.'),

 (0,
  'Una servidora pide que se corrija un dato de su historia laboral que, según ella, está equivocado y le está afectando una certificación. Un compañero le dice a usted que la historia laboral es un documento de la entidad y que «el servidor no puede andar pidiendo que le cambien lo que dice». Otro propone corregirlo de inmediato sin verificar nada, porque es ella quien mejor conoce sus propios datos. El dato que ella cuestiona aparece también en dos certificaciones ya expedidas.',
  '¿Cuál es la orientación correcta?',
  ['El habeas data le da derecho a conocer, actualizar y rectificar los datos que sobre ella reposen: debe radicarse su solicitud, verificarse contra los soportes y responderse de fondo y motivadamente.',
   'La servidora no tiene derecho a pedir modificaciones a la historia laboral porque es un documento de la entidad, y lo único que puede hacer es solicitar copia de lo que allí reposa.',
   'Debe corregirse de inmediato el dato que ella señala, porque el titular del dato es quien tiene la información correcta y la entidad debe atender su manifestación sin más trámite.',
   'Debe remitirse la solicitud a la oficina jurídica para que determine si procede, porque modificar un documento que ya fue archivado exige un concepto previo sobre la viabilidad del cambio.'],
  'Correcto. El <strong>habeas data</strong> (art. 15) le da a toda persona derecho a <strong>conocer, actualizar y rectificar</strong> las informaciones que se hayan recogido sobre ella. No es una concesión de la entidad: es un derecho. Se radica, se verifica contra los soportes y se responde de fondo y motivadamente.',
  'Negar el derecho desconoce el artículo 15. Pero corregir sin verificar es el extremo contrario: el dato debe contrastarse con los soportes, porque la historia laboral respalda liquidaciones y certificaciones. Y no hace falta un concepto previo para tramitar lo que la Constitución ya reconoce.'),

 (3,
  'En una capacitación, alguien afirma que «el Defensor del Pueblo actúa bajo la suprema dirección del Procurador General» —fórmula hoy derogada— y cita el artículo 281 de la Constitución. Otro servidor dice que eso lo leyó también en un material de estudio que circula entre los aspirantes. Un tercero duda y pregunta quién elige al Defensor. El jefe le pide a usted precisar el punto, porque varios aspirantes están estudiando con ese material.',
  '¿Cuál es la precisión correcta?',
  ['La afirmación es correcta: hoy el artículo 281 mantiene al Defensor del Pueblo bajo la suprema dirección del Procurador General, sin que ninguna reforma anterior lo haya derogado, y lo elige el Senado.',
   'La afirmación es correcta en cuanto a la dirección, pero no en cuanto a la elección: al Defensor lo elige el Consejo de Estado de terna elaborada por la Corte Suprema de Justicia.',
   'La afirmación es incorrecta porque el Defensor del Pueblo no hace parte del Ministerio Público, de modo que ninguna relación de dirección puede predicarse respecto del Procurador General.',
   'La afirmación está desactualizada: el Acto Legislativo 02 de 2015 derogó esa fórmula, y hoy el Defensor ejerce sus funciones de manera autónoma y lo elige la Cámara de Representantes.'],
  'Correcto. El <strong>Acto Legislativo 02 de 2015</strong> modificó el artículo 281: hoy el <strong>Defensor del Pueblo ejerce sus funciones de manera autónoma</strong> y es elegido por la <strong>Cámara de Representantes</strong> para un período institucional de cuatro años, de terna elaborada por el Presidente. Mucho material de estudio sigue repitiendo la fórmula derogada.',
  'La fórmula de la «suprema dirección» ya no existe, y quien elige no es el Senado ni el Consejo de Estado. Y el Defensor sí hace parte del Ministerio Público: el artículo 118 lo dice expresamente; lo que cambió es que ya no está subordinado.'),

 (1,
  'Un servidor de la entidad quiere aceptar, además de su empleo, un contrato de prestación de servicios con otra entidad pública, en horario distinto. Le pregunta a usted si puede y le dice que «como es en otro horario y en otra entidad, no hay problema». Un compañero le dice que lo que está prohibido es tener dos empleos públicos, pero que un contrato no es un empleo. El servidor insiste en que necesita una respuesta hoy porque debe firmar esta semana.',
  '¿Qué debe precisar?',
  ['Que puede hacerlo siempre que los horarios no se superpongan, porque la prohibición constitucional apunta a garantizar la dedicación efectiva y eso se cumple si no hay coincidencia de jornada.',
   'Que debe verificarse el régimen de inhabilidades e incompatibilidades, porque la Constitución prohíbe recibir más de una asignación del tesoro público salvo las excepciones legales, y orientarlo sobre el trámite.',
   'Que no puede hacerlo bajo ninguna circunstancia, porque todo vínculo adicional con el Estado está absolutamente prohibido para quien ocupa un empleo público, sin excepción de ninguna clase.',
   'Que no corresponde a la División pronunciarse sobre ese punto, porque se trata de una decisión personal del servidor que compromete únicamente su responsabilidad individual.'],
  'Correcto. El <strong>artículo 128</strong> prohíbe desempeñar simultáneamente más de un empleo público y <strong>recibir más de una asignación que provenga del tesoro público</strong>, salvo las excepciones que la ley señale. No es un asunto de horarios: es de régimen de incompatibilidades, y hay que verificarlo antes.',
  'Que los horarios no coincidan no resuelve el punto, y llamarlo «contrato» en vez de «empleo» tampoco: la prohibición alcanza las asignaciones del tesoro público. Pero tampoco es una prohibición absoluta —hay excepciones legales—, ni es un asunto que la División pueda desentenderse de orientar.'),

 (2,
  'Una persona solicita que se le entregue copia de todos los soportes que reposan en la historia laboral de un servidor de la entidad, invocando el principio de publicidad y la Ley de Transparencia. Entre los documentos hay incapacidades médicas, la hoja de vida y un examen médico ocupacional. La persona no acredita ninguna relación con el titular ni autorización suya, y sostiene que la negativa sería un acto de censura contra el derecho a la información.',
  '¿Cuál es la actuación correcta?',
  ['Entregar todo el expediente, porque la información en poder del Estado es pública por regla general y el principio de publicidad no admite restricciones basadas en la voluntad del titular.',
   'Negar la solicitud sin motivación, porque se trata de datos de un tercero y la entidad no está obligada a explicar las razones cuando la información solicitada pertenece a otra persona.',
   'Responder de manera motivada, explicando que los datos personales y en especial los de salud están protegidos por el artículo 15 y la Ley 1581, entregando lo que sí sea accesible e indicando los recursos.',
   'Trasladar la petición al servidor titular de la historia laboral para que sea él quien decida si autoriza la entrega, y responder al peticionario únicamente lo que el titular manifieste.'],
  'Correcto. La publicidad es la regla, pero la <strong>intimidad y el habeas data</strong> (art. 15) son su límite, y los <strong>datos de salud</strong> son sensibles. Lo que corresponde es una respuesta <strong>motivada</strong> que distinga qué se entrega y qué no, con su fundamento, e indique los recursos que proceden.',
  'Entregar todo desconoce los derechos del tercero. Negar sin motivar incumple el CPACA. Y trasladar la decisión al titular convierte una decisión de la autoridad en una consulta privada.'),

 (0,
  'Un servidor de carrera va a ser retirado por una causal legal. El jefe de su dependencia le pide a usted que proyecte el acto «sin entrar en detalles, para no darle argumentos» y que se le comunique el mismo día en que deba dejar el cargo, sin dar tiempo a nada. Le dice que entre menos sepa, menos problemas habrá para la entidad, y que la causal invocada es tan clara que no necesita explicación adicional en el documento. El servidor lleva once años en la entidad y está inscrito en carrera.',
  '¿Qué debe precisar?',
  ['Que el debido proceso aplica a toda actuación administrativa: el acto debe motivarse, notificarse en debida forma e indicar los recursos, y el servidor debe poder ejercer su defensa.',
   'Que el debido proceso solo rige en las actuaciones judiciales y disciplinarias, de modo que un acto de retiro puede adoptarse y comunicarse sin esas formalidades cuando hay causal legal.',
   'Que basta con que el acto invoque la causal legal, sin desarrollar los hechos, porque la sola mención de la norma aplicada satisface la exigencia constitucional de motivación del acto.',
   'Que el servidor podrá controvertir la decisión ante la jurisdicción, de modo que las garantías en sede administrativa pueden simplificarse para no dilatar una decisión ya adoptada.'],
  'Correcto. El <strong>artículo 29</strong> es explícito: el debido proceso se aplicará «a toda clase de actuaciones judiciales <strong>y administrativas</strong>». Eso significa acto <strong>motivado</strong>, <strong>notificado</strong> en debida forma, con <strong>indicación de recursos</strong> y con oportunidad real de defensa. No hay versión abreviada.',
  'Limitar el debido proceso a lo judicial desconoce el texto expreso. Invocar la causal sin desarrollar los hechos no es motivar. Y la existencia de una vía judicial posterior no autoriza a recortar las garantías en sede administrativa: las dos son exigibles.'),

 (3,
  'Dos servidoras en la misma situación de hecho reciben respuestas distintas a la misma solicitud, con pocas semanas de diferencia y sin que haya cambiado la norma. La segunda lo advierte, compara los dos documentos y reclama por escrito. Un compañero le dice a usted que «cada caso es distinto» y que no hay nada que explicar ni que revisar en la primera respuesta. El jefe pregunta cómo debe manejarse el asunto, porque la segunda servidora anunció que presentará una queja y porque hay otros expedientes del mismo tipo pendientes de respuesta.',
  '¿Cuál es la lectura correcta?',
  ['No hay problema alguno: la administración decide caso por caso y no está vinculada por sus decisiones anteriores, de modo que respuestas distintas no requieren justificación especial.',
   'Debe responderse a la segunda servidora invocando la decisión más reciente, porque es la que refleja el criterio actual de la entidad y deja sin efecto la posición anterior.',
   'Debe revocarse la primera respuesta para que ambas queden iguales, porque la igualdad exige que, ante dos decisiones distintas, prevalezca siempre la menos favorable al interesado.',
   'El derecho a la igualdad y el principio de aplicación uniforme exigen resolver igual los casos iguales: si el criterio cambia, debe motivarse el cambio, y el asunto debe revisarse.'],
  'Correcto. La <strong>igualdad</strong> (art. 13) tiene una proyección concreta en el procedimiento administrativo: los casos iguales se resuelven igual, y un <strong>cambio de criterio debe motivarse</strong>. Advertir una inconsistencia como esta no es entrometerse: es parte de administrar bien el proceso.',
  'Decir que «cada caso es distinto» sin mostrar en qué lo es es precisamente lo que la igualdad prohíbe. Imponer sin más la decisión reciente, o la menos favorable, resuelve la inconsistencia sacrificando al administrado en vez de justificar el criterio.'),

 (1,
  'En una reunión alguien sostiene que la Procuraduría «hace parte de la rama ejecutiva porque cumple funciones administrativas» y otro, que «es una rama más del poder público». Un tercero pregunta entonces quién integra el Ministerio Público, porque cree que es solo la PGN y sus procuradurías territoriales. El jefe le pide a usted precisar los dos puntos con fundamento constitucional, porque esa información va a quedar en el material de inducción que recibirán todos los servidores nuevos.',
  '¿Cuál es la precisión correcta?',
  ['La Procuraduría es parte de la rama ejecutiva porque ejerce función administrativa, y el Ministerio Público está integrado exclusivamente por la Procuraduría General de la Nación y sus dependencias.',
   'La Procuraduría es un órgano autónomo e independiente, no una rama ni parte de ellas (art. 113), y el Ministerio Público lo ejercen el Procurador, el Defensor del Pueblo, los procuradores delegados y los personeros (art. 118).',
   'La Procuraduría es una cuarta rama del poder público, con el mismo rango que la legislativa, la ejecutiva y la judicial, y el Ministerio Público lo integran la Procuraduría y la Contraloría General.',
   'La Procuraduría pertenece a la rama judicial porque ejerce el poder disciplinario, y el Ministerio Público está conformado por la Procuraduría y la Defensoría, bajo dirección del Consejo Superior.'],
  'Correcto. El <strong>artículo 113</strong> dice que, <em>además</em> de los órganos de las tres ramas, existen otros <strong>autónomos e independientes</strong>: la PGN es uno de ellos, no una rama ni parte de una. Y el <strong>artículo 118</strong> dice quiénes ejercen el Ministerio Público: el Procurador, el <strong>Defensor del Pueblo</strong>, los procuradores delegados, los personeros y los demás funcionarios que determine la ley.',
  'Ejercer función administrativa no ubica a un órgano en la rama ejecutiva. No es una «cuarta rama»: es un órgano autónomo. Y la Contraloría es órgano de control, pero no integra el Ministerio Público.'),

 (2,
  'Una persona presenta una tutela contra la entidad alegando que se le vulneró el derecho al trabajo porque no fue seleccionada en el concurso. En paralelo, otra persona que no participó en el concurso presenta una acción popular porque considera que la convocatoria afecta el patrimonio público y la moralidad administrativa. El jefe le pide a usted un cuadro que distinga para qué sirve cada mecanismo, porque en el equipo los confunden, porque de esa distinción depende qué dependencia prepara cada respuesta y en qué término, y porque ya ocurrió antes que se preparara la contestación equivocada.',
  '¿Cuál es la distinción correcta?',
  ['Ambos mecanismos protegen lo mismo y se diferencian solo en el procedimiento: la tutela es más rápida y la acción popular permite acumular a varias personas afectadas por el mismo hecho.',
   'La tutela protege derechos colectivos y la acción popular derechos individuales, de modo que en este caso los dos accionantes escogieron equivocadamente el mecanismo que invocaron.',
   'La tutela protege derechos fundamentales de una persona frente a una vulneración concreta; la acción popular protege derechos e intereses colectivos, como el patrimonio público o la moralidad administrativa.',
   'La tutela solo procede contra particulares y la acción popular solo contra entidades públicas, de modo que la primera acción es improcedente por dirigirse contra una entidad del Estado.'],
  'Correcto. La <strong>tutela</strong> (art. 86) protege <strong>derechos fundamentales</strong> de una persona frente a una vulneración concreta; la <strong>acción popular</strong> (art. 88) protege <strong>derechos e intereses colectivos</strong>: patrimonio público, moralidad administrativa, ambiente, espacio público. Objeto distinto, legitimación distinta.',
  'No protegen lo mismo ni se distinguen por el procedimiento. La afirmación que invierte los objetos es justamente el error típico. Y la tutela procede contra autoridades públicas como regla general: contra particulares es la excepción.'),

 (0,
  'Un jefe le pide a usted que no dé trámite a la solicitud de una persona «porque esa señora siempre está reclamando y ya cansa». Añade que, como no es servidora de la entidad y el asunto es menor, nadie va a notar si el escrito se queda sin respuesta. El escrito fue radicado, tiene número y en él la señora pide algo concreto sobre un trámite que efectivamente corresponde a la División. El término ya está corriendo y vence la semana entrante.',
  '¿Cuál es la actuación correcta?',
  ['Dar trámite a la solicitud como a cualquier otra, porque el derecho de petición es fundamental y no depende de quién lo ejerza ni de cuántas veces lo haya hecho antes esa persona.',
   'No darle trámite pero dejar constancia en el expediente de la instrucción recibida del jefe, de modo que la responsabilidad por la falta de respuesta recaiga en quien la impartió.',
   'Responderle con un oficio breve indicándole que sus solicitudes reiteradas constituyen un ejercicio abusivo del derecho de petición y que la entidad no atenderá nuevas peticiones suyas.',
   'Trasladar la solicitud a otra dependencia aunque no sea competente, de modo que el término corra allá y la División no quede en falta por una respuesta que el jefe no quiere dar.'],
  'Correcto. El derecho de petición es <strong>fundamental</strong> y se ejerce frente a toda autoridad, sin importar quién lo ejerza ni con qué frecuencia. Una instrucción de no tramitar un escrito radicado no es una orden que usted deba cumplir: lo que corresponde es tramitarlo.',
  'Dejar constancia de la instrucción no lo exime de la omisión. Declarar «abusivo» el ejercicio de un derecho fundamental por escrito es una afirmación que la entidad no puede sostener. Y remitir a una dependencia incompetente para que el término corra allá es un fraude al procedimiento.'),

 (3,
  'Un servidor comenta que, como la carrera es la regla general según el artículo 125, «todos los empleos de la Procuraduría deberían proveerse por concurso» y que los cargos de libre nombramiento y remoción son inconstitucionales. Otro responde que en los órganos autónomos no rige ese artículo. El jefe le pide a usted aclararlo para el material de inducción, porque la afirmación se está repitiendo entre los servidores nuevos y conviene zanjarla con el texto constitucional a la vista.',
  '¿Cuál es la aclaración correcta?',
  ['El servidor tiene razón: el artículo 125 no admite excepciones y cualquier empleo provisto sin concurso en un órgano del Estado es contrario a la Constitución.',
   'El artículo 125 no rige en los órganos autónomos e independientes, que tienen libertad para definir cómo proveen sus empleos sin sujeción a la regla general de la carrera.',
   'El artículo 125 rige únicamente para la rama ejecutiva, de modo que los órganos de control proveen sus empleos conforme a lo que disponga su propio reglamento interno.',
   'El artículo 125 hace de la carrera la regla general y señala como excepción, entre otros, los empleos de libre nombramiento y remoción: la excepción está en la propia Constitución.'],
  'Correcto. El <strong>artículo 125</strong> dice que los empleos son de carrera «con excepción de los de elección popular, los de <strong>libre nombramiento y remoción</strong>, los de trabajadores oficiales y los demás que determine la ley». La excepción no contradice la regla: está en el mismo texto que la establece.',
  'Afirmar que no hay excepciones desconoce el propio artículo. Y decir que el 125 no rige en los órganos autónomos o que solo rige en la rama ejecutiva es falso: rige en todos los órganos del Estado, lo que varía es qué sistema de carrera se aplica.'),

 (1,
  'Al revisar una solicitud, usted advierte que el peticionario es una persona en condición de discapacidad que pide que se le atienda de manera presencial con acompañamiento, y que el trámite habitual de la entidad es completamente virtual. Un compañero le dice que «el procedimiento es igual para todos» y que debe usar el canal virtual como los demás, porque hacer una excepción abriría la puerta a que todo el mundo pida atención presencial.',
  '¿Cuál es la lectura correcta del derecho a la igualdad?',
  ['El compañero tiene razón: la igualdad exige aplicar el mismo procedimiento a todas las personas, y hacer excepciones por condiciones individuales introduce tratos diferenciados injustificados.',
   'La igualdad no es uniformidad: el artículo 13 obliga a promover condiciones para que sea real y efectiva y a adoptar medidas a favor de grupos discriminados o en situación de debilidad manifiesta.',
   'Debe atenderse la solicitud de manera presencial únicamente si el peticionario aporta un certificado médico que acredite su condición y la imposibilidad de usar el canal virtual dispuesto.',
   'Debe remitirse el caso a una entidad especializada en atención a población con discapacidad, porque la entidad no cuenta con protocolos propios para ese tipo de atención diferencial.'],
  'Correcto. El <strong>artículo 13</strong> no se agota en tratar a todos igual: obliga al Estado a promover condiciones para que la igualdad sea <strong>real y efectiva</strong> y a adoptar medidas en favor de <strong>grupos discriminados o marginados</strong> y de personas en situación de <strong>debilidad manifiesta</strong>. Ajustar el canal de atención es exactamente eso.',
  'Confundir igualdad con uniformidad es el error de fondo. Exigir un certificado para acceder a un ajuste razonable añade una barrera. Y remitir a otra entidad traslada una obligación que es propia.'),

 (2,
  'Una servidora pide que la entidad certifique que no tiene sanciones disciplinarias, para un trámite personal. Un compañero le dice que eso no lo puede certificar la División «porque los antecedentes los lleva otra entidad» y otro, que se le expida la certificación «diciendo que no hay nada», sin consultar ningún registro. La servidora necesita el documento esta semana y aclara que el trámite para el que lo requiere le exige una certificación expedida por su entidad empleadora.',
  '¿Cuál es la actuación correcta?',
  ['Negar la solicitud e indicarle que debe obtener el documento directamente del sistema de información de antecedentes, porque la entidad no puede certificar sobre registros que no administra.',
   'Expedir la certificación afirmando que no registra sanciones, porque en la historia laboral que reposa en la División no aparece anotada ninguna y eso es suficiente respaldo documental.',
   'Radicar la solicitud, verificar qué puede certificar la entidad con sus propios registros y qué no, responder de fondo con esa distinción y orientarla sobre dónde obtener lo que exceda su alcance.',
   'Remitir la solicitud a la oficina de control interno disciplinario para que sea ella la que expida el documento, sin informar a la servidora, porque es la dependencia que conoce esos asuntos.'],
  'Correcto. La División <strong>certifica lo que sus propios registros respaldan</strong> —y el numeral 3 del artículo 63 le encarga expedir certificaciones sobre el personal vinculado—, pero no puede certificar lo que no administra. La respuesta correcta distingue las dos cosas y orienta sobre el resto.',
  'Negar sin verificar le niega lo que sí se le puede dar. Certificar «que no hay nada» sin consultar registro alguno es afirmar sin respaldo, en un documento que ella usará ante terceros. Y remitir sin informarle la deja sin saber qué pasó con su solicitud.'),

 (0,
  'Un aspirante al concurso pregunta en el punto de atención si es cierto que, por haber trabajado antes en la entidad como contratista, tiene «puntos adicionales» en el análisis de antecedentes. Un compañero le dice que sí, «porque conocer la entidad siempre cuenta». Otro le dice que no responda nada porque «eso lo define la convocatoria» y que cualquier explicación podría entenderse después como una promesa de la entidad.',
  '¿Cuál es la orientación correcta?',
  ['Explicarle que el ingreso se hace por mérito y que los factores y su puntaje son los que fije la convocatoria, indicarle dónde consultarla y radicar cualquier solicitud que quiera presentar.',
   'Confirmarle que la experiencia previa en la entidad otorga puntaje adicional, porque el conocimiento institucional es un factor que toda convocatoria valora en el análisis de antecedentes.',
   'Explicarle que no puede recibir orientación alguna sobre el concurso en el punto de atención, porque toda consulta debe dirigirse por escrito a la dependencia que administra la convocatoria.',
   'Confirmarle que no hay puntaje adicional y advertirle que insistir en ese punto podría interpretarse como un intento de obtener un trato preferente dentro del proceso de selección.'],
  'Correcto. El <strong>artículo 125</strong> establece el <strong>mérito</strong> como criterio de ingreso, y los factores y sus puntajes son los que la <strong>convocatoria</strong> fije: esa es la regla del juego y está publicada. Usted orienta, indica dónde consultar y radica lo que la persona quiera presentar.',
  'Afirmar un puntaje que la convocatoria no prevé crea una expectativa falsa. Negarse a orientar en el punto de atención incumple el deber de atención. Y advertirle que preguntar podría verse como un intento de trato preferente es tratar como sospechosa una pregunta legítima.'),
]
