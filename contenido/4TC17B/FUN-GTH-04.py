# -*- coding: utf-8 -*-
"""Día 17 · Talento humano IV: evaluación del desempeño y gestión del rendimiento."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _brenda import base, meta
from _lib import aplicar_todas as _ap
from _regimen import TODAS as _REGIMEN
from _fugas import DIAN as _FUGAS

META = meta(
    codigo='FUN-GTH-4TC17B-04',
    archivo='FUN-GTH-4TC17B-04-evaluacion-desempeno-gestion-rendimiento.html',
    dia=19,
    dias=23,
    titulo_doc='Talento humano IV: evaluación del desempeño y gestión del rendimiento',
    h1='Talento humano IV<br>Evaluación del desempeño y gestión del rendimiento',
    kicker='Día 19 · Conocimiento específico',
    sub='La evaluación es el instrumento que convierte el mérito en algo verificable, y por eso tiene reglas estrictas. Hoy verás el <strong>ciclo completo</strong> —concertación de compromisos, seguimiento, evidencias, calificación—, la <strong>evaluación del período de prueba</strong>, las <strong>evaluaciones parciales eventuales</strong>, la <strong>escala de calificación y sus efectos</strong>, el <strong>debido proceso</strong> de la calificación (notificación, recursos, firmeza), el <strong>impedimento del evaluador</strong> y la diferencia con el <strong>acuerdo de gestión</strong> de los gerentes públicos. Y, con módulo propio y verificado, <strong>cómo califica la PGN a sus servidores de carrera</strong>, que no es como lo hace el régimen general.',
    badges=['⏱ 100-120 min', '📊 Evaluación del desempeño', '📖 Específico'],
    fmeta='Talento humano IV: evaluación del desempeño y gestión del rendimiento (Ley 909 de 2004 y Decreto Ley 262 de 2000, arts. 218-226)',
    alerta='Talento humano IV: evaluación del desempeño y gestión del rendimiento',
)

MOD_PGN = '''
      <div class="modulo-head"><div class="modulo-n">★</div><h3>Cómo califica la PGN: la carrera especial, artículo por artículo</h3></div>
      <div class="b-texto">
        <p>Todo lo anterior describe el sistema del <strong>régimen general</strong>, administrado por la CNSC. La carrera de la Procuraduría no se rige por él: el <strong>Decreto Ley 262 de 2000</strong> le dedica un título propio, y de allí salen varias preguntas de la prueba porque las cifras son distintas de las que uno esperaría.</p>
        <div class="tabla-wrap"><table>
          <thead><tr><th>Art.</th><th>Lo que dispone</th></tr></thead>
          <tbody>
            <tr><td><strong>183</strong></td><td>La carrera es un <strong>sistema técnico de administración de personal</strong>: el ingreso, la permanencia y el ascenso se basan <strong>exclusivamente en el mérito</strong>.</td></tr>
            <tr><td><strong>218</strong></td><td>El <strong>período de prueba dura cuatro meses</strong>, y la Comisión de Carrera adopta sus instrumentos de evaluación.</td></tr>
            <tr><td><strong>222</strong></td><td>El servidor debe ser calificado dentro de los <strong>quince días hábiles siguientes</strong> al período de prueba.</td></tr>
            <tr><td><strong>223</strong></td><td>La calificación valora la gestión, y <strong>la Comisión de Carrera adopta los instrumentos y los factores</strong> de valoración.</td></tr>
            <tr><td><strong>224</strong></td><td>La calificación sirve para <strong>adquirir derechos de carrera</strong>, determinar la <strong>permanencia</strong>, conceder <strong>estímulos</strong>, participar en <strong>ascensos</strong> y otorgar <strong>comisiones de estudio</strong>.</td></tr>
            <tr><td><strong>225</strong></td><td>Los <strong>cuatro factores</strong> son: <strong>calidad</strong>, <strong>eficiencia o rendimiento</strong>, <strong>responsabilidad</strong> y <strong>organización del trabajo</strong>.</td></tr>
            <tr><td><strong>226</strong></td><td>La calificación es un <strong>seguimiento permanente</strong> del desempeño y <strong>debe ser motivada</strong>.</td></tr>
            <tr><td><strong>193</strong></td><td>Para concursar por <strong>ascenso</strong> se exige calificación <strong>igual o superior al 70 %</strong>, <strong>no haber sido sancionado disciplinariamente</strong> el año anterior y haber obtenido al menos <strong>70 %</strong> en los cursos de reinducción.</td></tr>
          </tbody>
        </table></div>
        <div class="ojo"><b>Ojo en la prueba:</b> los cuatro factores del <mark>artículo 225</mark> —calidad, eficiencia o rendimiento, responsabilidad y organización del trabajo— son preguntables tal cual, y conviene memorizarlos. Dos de ellos, además, aparecen entre tus <strong>competencias comportamentales</strong> evaluadas: <em>Organización del Trabajo</em> y <em>Responsabilidad con la Organización</em>. No es casualidad: la entidad evalúa en el concurso lo mismo que después calificará en el empleo.</div>
        <h4>Qué hace aquí la División de Gestión Humana</h4>
        <p>Conviene no confundir tres papeles. <strong>Califica</strong> el jefe inmediato, conforme a los instrumentos adoptados. <strong>Adopta los instrumentos y los factores</strong> la <strong>Comisión de Carrera</strong> (art. 223). Y la <strong>División de Gestión Humana</strong> presta <strong>apoyo humano y logístico a la Comisión de Carrera</strong> (art. 63, núm. 12), administra el proceso, custodia las calificaciones en la historia laboral y vela por los términos. El Técnico en Criminalística 4TC-17, dentro de la División, <strong>no evalúa a nadie</strong>: verifica que el proceso se cumpla, registra, archiva y avisa.</p>
        <div class="practica">
          <div class="practica-head">🗂️ En la práctica</div>
          <div class="practica-body">
            <p>Una servidora supera su período de prueba el día 3. El jefe inmediato le dice a usted que «la califica el mes entrante, cuando tenga tiempo». Usted no lo deja pasar: el <strong>artículo 222</strong> fija <strong>quince días hábiles</strong> para calificar, y de esa calificación depende que ella adquiera derechos de carrera. Lo que corresponde es informarle el término por escrito, avisar al jefe de la División y dejar constancia. Usted no califica —eso es del jefe inmediato—, pero sí es quien controla el término, y de ese control depende un derecho de la servidora.</p>
          </div>
        </div>
        <div class="box info"><div class="box-title">🧭 Síntesis del módulo</div><p><strong>Síntesis del módulo:</strong> la PGN califica a sus servidores de carrera conforme al Decreto Ley 262 de 2000: período de prueba de <strong>cuatro meses</strong> (art. 218), calificación dentro de los <strong>quince días hábiles siguientes</strong> (art. 222), instrumentos y factores adoptados por la <strong>Comisión de Carrera</strong> (art. 223), <strong>cuatro factores</strong> —calidad, eficiencia o rendimiento, responsabilidad y organización del trabajo— (art. 225) y calificación <strong>motivada</strong> y de seguimiento permanente (art. 226). Califica el jefe inmediato; la División administra el proceso y apoya a la Comisión de Carrera.</p></div>
      </div>
'''

SEC = base('guias/FUN-GHI-03-gestion-rendimiento-evaluacion-desempeno.html', MOD_PGN)
SEC = _ap(SEC, _FUGAS, estricto=False)   # restos de la base de la DIAN

SEC = _ap(SEC, _REGIMEN, estricto=False)   # carrera especial PGN, no CNSC

QUIZ_INTRO = ('Responde estas 15 preguntas de juicio situacional, tipo prueba escrita de la PGN, sobre el ciclo de '
              'la evaluación del desempeño, el período de prueba, la escala y sus efectos, el debido proceso de la '
              'calificación y el papel de la División de Gestión Humana. Varias se resuelven recordando que en la '
              'PGN rige el Decreto Ley 262 de 2000, no el régimen general.')

P = [
 (2,
  'Un jefe de dependencia llega a la División de Gestión Humana con las calificaciones de su equipo ya diligenciadas y firmadas, y le pide a usted que «las suba al sistema y listo». Al revisarlas usted nota que todas las personas tienen exactamente el mismo puntaje, que ninguna trae evidencias anexas y que en el espacio de observaciones aparece la misma frase copiada. El jefe le dice que está muy ocupado, que su equipo «trabaja bien parejo» y que no ve necesidad de complicar un trámite que siempre se ha hecho así.',
  '¿Cuál es la actuación correcta de su parte?',
  ['Subir las calificaciones al sistema tal como vienen, porque el jefe inmediato es el evaluador y la División no puede entrar a cuestionar el contenido de una valoración que ya está firmada.',
   'Subirlas al sistema y, en paralelo, enviar un correo al jefe recomendándole que la próxima vez diferencie los puntajes, para no retrasar un trámite que ya viene firmado por el competente.',
   'Devolver el trámite indicando por escrito qué requisitos del instrumento faltan, informar al jefe de la División y dejar constancia, sin entrar a valorar si los puntajes son altos o bajos.',
   'Convocar al equipo del jefe para preguntarles si están de acuerdo con la calificación recibida y, con sus respuestas, decidir si el trámite puede continuar o debe devolverse al evaluador.'],
  'Correcto. Usted no evalúa ni discute el puntaje: eso es del jefe inmediato. Pero sí verifica que el <strong>instrumento</strong> esté completo —evidencias, motivación individual— porque el artículo 226 exige que la calificación sea <strong>motivada</strong>, y una frase copiada para todos no motiva nada. Devolver con indicación escrita de lo que falta es administrar el proceso, no invadirlo.',
  'Subirla tal cual convierte a la División en notaría de un trámite incompleto y deja al servidor sin una calificación motivada que pueda controvertir. Recomendar «para la próxima» no corrige la de ahora. Y preguntarle al equipo evaluado si está de acuerdo convierte la administración del proceso en una consulta que no le corresponde.'),

 (0,
  'Una servidora de la Procuraduría superó su período de prueba el día 3 de este mes. Su jefe inmediato le comenta a usted, de paso, que la calificará «el mes entrante, cuando baje la carga», porque ahora está en el cierre de un informe. La servidora, que sabe que de esa calificación depende su inscripción en carrera, le pregunta a usted si eso puede esperar. Usted revisa el expediente y confirma la fecha exacta en que terminó el período de prueba y que no hay ninguna novedad que lo haya interrumpido.',
  '¿Qué corresponde hacer?',
  ['Informar por escrito al jefe el término de quince días hábiles que fija el artículo 222, avisar al jefe de la División, dejar constancia y orientar a la servidora sobre el estado real del trámite.',
   'Esperar a que el jefe disponga de tiempo, porque la calificación es una facultad del evaluador y la División no puede imponerle un plazo que interfiera con sus prioridades de trabajo.',
   'Proyectar usted mismo una calificación provisional favorable para que la servidora no pierda su inscripción en carrera, y someterla a la firma del jefe cuando este regrese del cierre del informe.',
   'Indicarle a la servidora que presente un derecho de petición al jefe de su dependencia, porque es ella la interesada y la División no puede intervenir en una relación entre evaluador y evaluado.'],
  'Correcto. El <strong>artículo 222 del Decreto Ley 262 de 2000</strong> fija <strong>quince días hábiles</strong> para calificar después del período de prueba, y de esa calificación dependen los derechos de carrera de la servidora. Usted no califica, pero sí controla el término: lo informa por escrito, avisa y deja constancia.',
  'El término no depende de la carga de trabajo del evaluador. Proyectar una calificación por él es usurpar la evaluación. Y mandar a la servidora a presentar un derecho de petición traslada a ella una gestión que es administración del proceso, y que es justamente lo que hace la División.'),

 (3,
  'Un servidor recibe su calificación anual, no está de acuerdo y se acerca a su puesto. Pregunta si puede hacer algo, en qué término y ante quién. Un compañero suyo le dice al servidor que «contra eso no hay recurso porque es una valoración del jefe» y otro, que «puede ir directamente a demandar». El servidor le pide a usted una respuesta clara porque dice que ya perdió dos días averiguando y no quiere que se le venza nada. Usted tiene a la vista el acto de calificación y la constancia de su notificación.',
  '¿Cuál es la orientación correcta?',
  ['No procede recurso alguno porque la calificación es una valoración subjetiva del evaluador, de modo que la única vía del servidor es acudir ante la jurisdicción de lo contencioso administrativo.',
   'Puede presentar su inconformidad en cualquier momento mientras permanezca en el empleo, porque la calificación no adquiere firmeza y puede revisarse cada vez que el servidor lo solicite.',
   'Debe esperar a la siguiente calificación y pedir allí que se compensen los puntos, porque las calificaciones se revisan de manera acumulada al cierre de cada ciclo de evaluación anual.',
   'La calificación es un acto administrativo que se notifica y contra el cual proceden los recursos en los términos previstos, de modo que debe orientarlo sobre el recurso, el término y ante quién se presenta, y dejar constancia.'],
  'Correcto. La calificación es un <strong>acto administrativo</strong>: se notifica, admite recursos y adquiere firmeza. El artículo 226 exige además que sea <strong>motivada</strong>, y esa motivación es justamente lo que permite controvertirla. Orientar bien aquí es decisivo, porque el término corre.',
  'Decir que no hay recurso le cierra la vía interna y lo manda a un proceso judicial innecesario. La calificación sí adquiere firmeza, de modo que no puede controvertirse en cualquier momento. Y no existe una compensación de puntos entre ciclos.'),

 (1,
  'En una reunión de inducción, un servidor pregunta cuáles son los factores con los que lo van a calificar en la Procuraduría. Un compañero responde que «son los mismos del acuerdo de la CNSC, que es la norma nacional», y otro dice que «cada jefe arma los suyos según lo que le interese del cargo». El servidor insiste en que necesita saberlo porque quiere prepararse, y el jefe de la División le pide a usted que precise el punto con fundamento normativo.',
  '¿Cuál es la respuesta correcta?',
  ['Los factores son los que fije el acuerdo vigente de la Comisión Nacional del Servicio Civil, porque es la norma que unifica la evaluación del desempeño de todos los servidores públicos del país.',
   'El artículo 225 del Decreto Ley 262 de 2000 fija cuatro factores —calidad, eficiencia o rendimiento, responsabilidad y organización del trabajo— y los instrumentos los adopta la Comisión de Carrera.',
   'Cada jefe inmediato define los factores aplicables a su equipo al concertar los compromisos, porque es quien conoce las funciones concretas y puede ajustar la evaluación al puesto de trabajo.',
   'Los factores los fija cada año el Procurador General mediante resolución, de modo que no existen factores permanentes y el servidor debe consultar la resolución vigente en cada ciclo.'],
  'Correcto. El <strong>artículo 225</strong> enumera cuatro factores: <strong>calidad, eficiencia o rendimiento, responsabilidad y organización del trabajo</strong>. Y el <strong>artículo 223</strong> deja en la <strong>Comisión de Carrera</strong> la adopción de los instrumentos y los factores de valoración. Ni la CNSC ni el jefe inmediato los definen.',
  'La CNSC no administra la carrera de la PGN. El jefe inmediato califica, pero no inventa los factores. Y aunque el Procurador reglamenta varias materias del concurso, los instrumentos de calificación los adopta la Comisión de Carrera.'),

 (2,
  'Un jefe debe calificar a una servidora con la que tuvo un conflicto personal fuerte hace unos meses, que terminó en una queja ante la oficina de convivencia. Él mismo se lo comenta a usted y le pregunta qué debe hacer, porque dice que puede ser objetivo pero teme que ella no lo crea. La servidora, por su parte, ya manifestó verbalmente que no confía en esa evaluación. El ciclo de calificación cierra en dos semanas y no hay otro evaluador designado.',
  '¿Cuál es la orientación correcta?',
  ['Que califique normalmente, porque un conflicto personal no es causal de impedimento y lo que la norma exige es que la calificación se motive con evidencias objetivas del desempeño.',
   'Que no califique y deje el espacio en blanco hasta que termine el trámite de la queja ante la oficina de convivencia, para que la calificación no quede contaminada por ese antecedente.',
   'Que manifieste el impedimento por escrito ante quien corresponde, antes de calificar, para que el competente decida si lo acepta y designe evaluador, y que usted deje constancia y controle el término.',
   'Que califique y anexe al instrumento una constancia explicando el conflicto, de modo que quien revise la calificación valore ese antecedente si la servidora llega a presentar un recurso.'],
  'Correcto. La imparcialidad protegida es también la <strong>aparente</strong>: lo que corresponde es <strong>manifestar el impedimento por escrito y antes de evaluar</strong>, para que otro decida y, si lo acepta, designe evaluador. Y aquí está su papel: dejar constancia y <strong>controlar el término</strong>, porque el ciclo no se suspende solo.',
  'Calificar «siendo objetivo» no resuelve la apariencia de parcialidad. Dejar el espacio en blanco incumple el término y perjudica a la servidora. Y calificar primero y explicar después invierte el orden: la decisión sobre quién evalúa debe tomarse antes.'),

 (0,
  'Al iniciar el ciclo, un jefe le dice a usted que va a «concertar» los compromisos de su equipo enviándoles por correo un formato ya diligenciado con las metas que él definió, para que cada uno lo firme y lo devuelva. Le explica que así se ahorra reuniones y que las metas son las mismas del plan de la dependencia, de modo que no hay nada que discutir. Un servidor del equipo ya le comentó a usted que no entiende qué se espera de él ni con qué se le va a medir.',
  '¿Qué debe precisar?',
  ['Que la concertación supone un diálogo entre evaluador y evaluado sobre compromisos y evidencias, de modo que un formato enviado para firma no concierta nada y deja la evaluación sin base verificable.',
   'Que el procedimiento propuesto es válido porque lo esencial es que los compromisos consten por escrito y estén firmados por ambas partes, con independencia de cómo se haya llegado a ellos.',
   'Que el jefe debe enviar el formato pero permitir que cada servidor proponga sus propias metas, de modo que la evaluación recaiga sobre los compromisos que cada uno considere alcanzables.',
   'Que la concertación no es obligatoria cuando las metas provienen del plan de la dependencia, porque en ese caso los compromisos individuales se derivan automáticamente de las metas institucionales.'],
  'Correcto. <strong>Concertar no es notificar</strong>: supone un diálogo en el que se acuerdan compromisos, se precisa qué se espera y se define con qué evidencias se medirá. Un formato enviado para firma deja al servidor sin saber con qué lo van a medir, y deja al evaluador sin base verificable para calificar.',
  'La firma no sanea la falta de concertación. Tampoco se trata de que cada servidor fije sus propias metas: el acuerdo parte de las metas institucionales. Y la existencia de un plan de dependencia no vuelve automáticos los compromisos individuales.'),

 (1,
  'Un jefe de dependencia fue trasladado a mitad del ciclo de evaluación. Pregunta a la División si debe calificar a su antiguo equipo antes de irse, si debe hacerlo el jefe que llega o si simplemente se espera al cierre anual. Un compañero suyo le dice que «el que esté al final es el que califica todo el año, para no fragmentar». El servidor que más le preocupa al jefe saliente tiene un desempeño muy distinto al que tenía al comenzar el ciclo.',
  '¿Cuál es la respuesta correcta?',
  ['Debe esperarse al cierre anual y calificar quien esté entonces a cargo, porque fragmentar la evaluación en tramos impide valorar el desempeño del servidor como un conjunto coherente.',
   'Procede una evaluación parcial por el tiempo en que el jefe saliente tuvo a cargo al servidor, que después se integra con la del jefe entrante, de modo que cada tramo lo califica quien lo observó.',
   'Debe calificar el jefe entrante la totalidad del período, porque es quien asume la dependencia y, con ella, la responsabilidad por todas las actuaciones administrativas pendientes de su equipo.',
   'No procede calificación alguna en ese ciclo porque el cambio de evaluador interrumpe la evaluación, y el período se acumula al siguiente, que será calificado por el jefe entrante en su totalidad.'],
  'Correcto. El cambio de evaluador es justamente uno de los supuestos de la <strong>evaluación parcial</strong>: cada tramo lo califica quien efectivamente observó el desempeño, y los tramos se integran. Así nadie califica lo que no vio, que es la garantía de fondo de todo el sistema.',
  'Dejar que «el que esté al final» califique todo el año hace que alguien valore un desempeño que no presenció. Y suprimir el ciclo por un cambio administrativo le quita al servidor un año de evaluación del que dependen derechos.'),

 (3,
  'Un servidor le dice que su jefe lo calificó mal «por antipatía» y que no hay forma de demostrarlo porque «la evaluación es subjetiva». Le pide a usted consejo sobre qué puede hacer de cara al próximo ciclo para protegerse. Usted revisa el expediente y ve que en el ciclo anterior no hay ninguna evidencia anexa, ni del servidor ni del jefe, y que la calificación tiene una motivación de dos líneas. El nuevo ciclo empieza la semana entrante.',
  '¿Cuál es la orientación más útil y correcta?',
  ['Explicarle que la evaluación es en efecto subjetiva y que lo único que puede hacer es intentar mejorar la relación personal con su jefe antes de que comience el nuevo ciclo de calificación.',
   'Ofrecerle revisar con él la calificación anterior y señalarle los puntos en los que, a juicio de usted, el jefe se equivocó, para que los use como argumento en el próximo recurso que presente.',
   'Recomendarle que solicite por escrito un cambio de evaluador para el nuevo ciclo, porque la desconfianza manifestada hace inviable que el mismo jefe pueda valorarlo con imparcialidad.',
   'Explicarle que la evaluación se sustenta en evidencias y que puede ir documentando sus avances durante el ciclo, además de participar activamente en la concertación de compromisos y sus seguimientos.'],
  'Correcto. El antídoto contra la arbitrariedad no es la relación personal: es el <strong>portafolio de evidencias</strong>. Compromisos concertados por escrito, seguimientos documentados y productos que acreditan lo hecho convierten una discusión de impresiones en una discusión de hechos, que es donde el servidor puede defenderse.',
  'Decirle que la evaluación es subjetiva lo desarma. Darle su opinión sobre los errores del jefe compromete la imparcialidad de la División en un asunto que puede llegar a recurso. Y el cambio de evaluador no procede por la sola desconfianza del evaluado: el impedimento lo manifiesta el evaluador y lo decide el competente.'),

 (2,
  'Una servidora inscrita en carrera obtiene calificación no satisfactoria, ya en firme. El jefe de su dependencia le pide a usted que proyecte «la carta de despido» para que firme el Procurador, y le dice que la quiere lista mañana. Otro compañero sostiene que una calificación no satisfactoria no produce ningún efecto por sí sola y que lo que procede es un plan de mejoramiento. La servidora, por su parte, pregunta qué va a pasar con su empleo y si todavía puede hacer algo.',
  '¿Qué es lo correcto?',
  ['Proyectar el retiro invocando la facultad del nominador, porque una vez en firme la calificación no satisfactoria el nominador recupera la discrecionalidad para prescindir de los servicios de la servidora.',
   'Explicar que la calificación no satisfactoria no tiene efecto alguno sobre la permanencia y que lo único procedente es un plan de mejoramiento concertado con el jefe para el siguiente ciclo.',
   'Explicar que la calificación es uno de los elementos que determinan la permanencia en carrera y que el retiro, si procede, se funda en esa causal legal y en el acto del competente, no en una carta.',
   'Proyectar el retiro pero condicionarlo a que la servidora no presente recursos dentro de los diez días siguientes, de modo que el acto solo produzca efectos si ella guarda silencio en ese término.'],
  'Correcto. El <strong>artículo 224</strong> es explícito: la calificación sirve, entre otras cosas, para <strong>determinar la permanencia</strong> en la carrera. No es inocua, pero tampoco es una carta de despido: el retiro, si procede, se funda en la <strong>causal legal</strong> y se adopta por <strong>acto del competente</strong>, con su motivación y su notificación.',
  'No hay «facultad discrecional» frente a un empleado de carrera: hay causal legal. Decir que la calificación no tiene efectos desconoce el artículo 224. Y un acto condicionado a que nadie recurra no es un acto administrativo: es una amenaza.'),

 (0,
  'En una capacitación, alguien afirma que «la evaluación del desempeño y el acuerdo de gestión son lo mismo, solo cambia el nombre según el cargo». Otro sostiene que el acuerdo de gestión aplica a todos los servidores de la entidad. El jefe de la División le pide a usted precisar la diferencia, porque en el equipo hay confusión sobre qué instrumento se le aplica a cada quien y la semana entrante empieza el ciclo. En la entidad hay tanto empleados de carrera como gerentes públicos.',
  '¿Cuál es la distinción correcta?',
  ['La evaluación del desempeño se aplica a los empleados de carrera y a quienes la norma determine, mientras que el acuerdo de gestión es el instrumento propio de los gerentes públicos y valora el compromiso con resultados.',
   'Son el mismo instrumento con denominaciones distintas según el nivel jerárquico del empleo, de modo que su contenido, su procedimiento y sus efectos jurídicos son en todo equivalentes.',
   'El acuerdo de gestión se aplica a todos los servidores de la entidad y la evaluación del desempeño solo a quienes se encuentran en período de prueba, antes de adquirir derechos de carrera.',
   'La evaluación del desempeño la hace el jefe inmediato y el acuerdo de gestión lo hace la oficina de planeación, pero ambos recaen sobre las mismas personas y en el mismo ciclo anual.'],
  'Correcto. Son instrumentos distintos, con destinatarios, contenido y efectos distintos. La <strong>evaluación del desempeño</strong> recae sobre empleados de carrera y sobre quienes la norma determine; el <strong>acuerdo de gestión</strong> es propio de los <strong>gerentes públicos</strong> y se concentra en el compromiso con resultados institucionales.',
  'No son el mismo instrumento con otro nombre, ni el acuerdo de gestión cubre a todos los servidores, ni la diferencia está en quién lo tramita: está en a quién se aplica y qué valora.'),

 (1,
  'Un servidor nombrado en provisionalidad le pregunta por qué a él no le concertaron compromisos ni lo van a calificar como a sus compañeros de carrera, y dice que eso le parece una discriminación que piensa reclamar. Añade que lleva tres años en el cargo con buen desempeño y que su jefe está dispuesto a certificarlo. Le pide a usted que le explique qué consecuencias tiene esa diferencia para su situación en la entidad.',
  '¿Cuál es la explicación correcta?',
  ['Que tiene razón y que debe exigirse su calificación en los mismos términos que a los empleados de carrera, porque el principio de igualdad impide tratar de manera distinta a quienes desempeñan el mismo empleo.',
   'Que el sistema de evaluación del desempeño con efectos de carrera está previsto para los empleados de carrera y para el período de prueba, y que su desempeño puede valorarse por otros instrumentos sin que eso le genere derechos de carrera.',
   'Que no se le evalúa porque su vínculo es precario y puede terminar en cualquier momento sin motivación alguna, de modo que una evaluación carecería por completo de utilidad práctica para él.',
   'Que sí debe ser calificado con el mismo instrumento y que, si obtiene calificación sobresaliente durante tres años continuos, adquiere los derechos de carrera sin necesidad de concurso.'],
  'Correcto. La evaluación con <strong>efectos de carrera</strong> está prevista para los empleados de carrera y para el período de prueba. Que al provisional se le valore el desempeño por otros medios es posible y hasta conveniente, pero <strong>no le genera derechos de carrera</strong>: esos solo se adquieren por concurso.',
  'Tratar igual las dos situaciones no es igualdad: son situaciones jurídicas distintas. Decirle que su vínculo es precario y que nada sirve es innecesariamente duro e incompleto. Y afirmar que tres calificaciones sobresalientes dan carrera es sencillamente falso.'),

 (3,
  'Un servidor que viene de otra entidad pregunta si en la Procuraduría la evaluación comportamental se hace con las competencias del Decreto 815 de 2018, como en su entidad anterior. Un compañero responde que sí, «porque esa es la norma nacional de competencias», y otro, que en la Procuraduría «no se evalúa nada comportamental». El jefe le pide a usted precisar el punto, porque de ahí depende qué instrumento se aplica.',
  '¿Cuál es la precisión correcta?',
  ['En la Procuraduría se aplican directamente las competencias del Decreto 815 de 2018, porque es la norma que unifica el catálogo de competencias laborales de todos los servidores públicos del país.',
   'En la Procuraduría no se valora ningún aspecto comportamental, porque la calificación de su carrera especial se limita exclusivamente a los resultados cuantitativos del trabajo realizado.',
   'Las competencias del Decreto 815 de 2018 solo se aplican en los concursos de ingreso y nunca en la calificación de quienes ya están vinculados y desempeñan un empleo de carrera.',
   'La PGN tiene carrera especial: los factores de calificación los fija el artículo 225 del Decreto Ley 262 de 2000 y los instrumentos los adopta la Comisión de Carrera, de modo que no se aplica sin más el catálogo del régimen general.'],
  'Correcto. Es la misma idea de siempre, aplicada aquí: la PGN tiene <strong>carrera especial</strong>. Sus factores están en el <strong>artículo 225</strong> —calidad, eficiencia o rendimiento, responsabilidad y organización del trabajo— y los <strong>instrumentos los adopta la Comisión de Carrera</strong> (art. 223). El catálogo del régimen general no se traslada automáticamente.',
  'Aplicar sin más la norma del régimen general desconoce el régimen especial. Decir que no se valora nada comportamental es falso: dos de los cuatro factores del artículo 225 —responsabilidad y organización del trabajo— son justamente de ese orden. Y la afirmación sobre los concursos es una invención.'),

 (0,
  'Una calificación fue suscrita por el evaluador hace tres semanas, pero nunca se notificó al servidor: quedó archivada en la carpeta de la dependencia. Ahora el jefe le pide a usted que la registre en la historia laboral «porque ya está firmada» y que la dé por surtida. El servidor no la conoce. Usted verifica que no hay constancia de notificación ni de que se le haya entregado copia, y que el ciclo siguiente ya comenzó.',
  '¿Cuál es la actuación correcta?',
  ['Advertir por escrito que sin notificación el acto no produce efectos frente al servidor, informar al competente para que se surta la notificación y dejar constancia, antes de darla por surtida.',
   'Registrarla en la historia laboral porque está firmada por el evaluador competente, y dejar una anotación que advierta que la notificación quedó pendiente de realizarse en una fecha posterior.',
   'Notificarla usted mismo de inmediato al servidor para subsanar la omisión, dejando constancia de la fecha real en que se hizo y de que el retraso no fue imputable a la División de Gestión Humana.',
   'Archivar la calificación sin registrarla y esperar al cierre del ciclo siguiente, de modo que ambas se notifiquen juntas y el servidor pueda controvertirlas en un mismo acto si lo considera.'],
  'Correcto. Un acto administrativo <strong>no produce efectos frente a quien no ha sido notificado</strong>. Dar por surtida una calificación que el servidor no conoce le quita, de hecho, la posibilidad de recurrirla. Lo que corresponde es advertirlo por escrito, informar al competente y dejar constancia.',
  'Registrarla con una nota no sanea la falta de notificación. Notificarla usted por su cuenta puede exceder lo que le corresponde y, mal hecha, agrava el defecto. Y acumular dos ciclos para notificarlos juntos multiplica el problema.'),

 (2,
  'Un jefe quiere calificar a un servidor basándose en un incidente ocurrido la última semana del ciclo, que considera muy grave, y dejar de lado el resto del año, que fue satisfactorio. Le dice a usted que «lo último es lo que cuenta» y le pide el formato. El servidor, por su parte, tiene documentados sus seguimientos trimestrales con resultados cumplidos. El ciclo cierra el viernes y el jefe insiste en entregar la calificación mañana.',
  '¿Qué debe precisar?',
  ['Que el jefe puede ponderar como considere los hechos del ciclo, porque la evaluación es una valoración integral cuya ponderación concreta corresponde exclusivamente al criterio del evaluador.',
   'Que debe esperar a que el incidente de la última semana sea investigado y resuelto, y que mientras tanto la calificación del ciclo queda suspendida hasta que se aclare lo ocurrido.',
   'Que el artículo 226 define la calificación como un seguimiento permanente del desempeño y exige que sea motivada, de modo que debe valorar todo el ciclo con sus evidencias y no un solo hecho.',
   'Que el incidente no puede tenerse en cuenta en absoluto porque ocurrió en la última semana del ciclo y no alcanzó a ser objeto de un seguimiento previo concertado con el servidor.'],
  'Correcto. El <strong>artículo 226</strong> define la calificación como un <strong>seguimiento permanente</strong> del desempeño y exige que sea <strong>motivada</strong>. Reducir un año a un incidente desconoce las dos cosas. El hecho puede valorarse —y, si es grave, tener su propia vía—, pero no puede borrar los seguimientos documentados del ciclo.',
  'La ponderación no es libre: está acotada por la exigencia de seguimiento permanente y motivación. Suspender la calificación incumple el término. Y excluir el incidente por completo es el error contrario: también hace parte del ciclo.'),

 (1,
  'El jefe de la División le encarga preparar el informe de cierre del ciclo de evaluación. Al consolidar, usted encuentra que tres dependencias no entregaron calificaciones, que dos entregaron sin evidencias y que una entregó fuera del término. Un compañero le dice que reporte solo el total de entregadas «para no exponer a nadie» y otro, que reporte los nombres de los jefes incumplidos con una recomendación de sanción. El informe se remite a la Secretaría General esta semana.',
  '¿Cómo debe elaborar el informe?',
  ['Reportar únicamente el total de calificaciones entregadas, porque el informe tiene una finalidad estadística y señalar dependencias específicas excede el objeto para el que fue solicitado.',
   'Reportar con precisión qué dependencias no entregaron, cuáles entregaron incompletas y cuál lo hizo fuera del término, sin calificar conductas ni recomendar medidas, y dejar constancia de los requerimientos hechos.',
   'Reportar los nombres de los jefes incumplidos junto con una recomendación de las medidas que la Secretaría General debería adoptar frente a cada uno, para que la reincidencia no quede sin consecuencia.',
   'Retrasar el informe hasta que las tres dependencias faltantes entreguen sus calificaciones, de modo que el documento refleje un cumplimiento completo y no genere un conflicto innecesario con sus jefes.'],
  'Correcto. El informe debe decir <strong>exactamente qué pasó</strong>: eso es administrar el proceso. Pero no califica conductas ni recomienda medidas, porque eso corresponde a quien tiene la competencia. Y las constancias de los requerimientos que usted hizo son parte del informe, porque muestran que el control se ejerció.',
  'Reportar solo el total oculta precisamente lo que el informe debe revelar. Recomendar sanciones excede su rol. Y retrasar el informe para que «dé completo» falsea el estado real del ciclo y traslada el incumplimiento al informe mismo.'),
]
