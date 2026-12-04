# -*- coding: utf-8 -*-
"""Restos de la entidad de origen en las guías que se armaron sobre bases de la DIAN.

Los reemplazos de identidad cambian el nombre del cargo y de la entidad, pero
no el sustrato temático. Las guías de CPACA de este curso se construyeron sobre
`guias/FUN-ADM-09-cpaca-principios-procedimiento.html`, que es de la DIAN, y
llegaron a producción diciendo que el cargo custodia mercancías, que en los
días 9 a 16 se estudió almacenamiento y SIIF, y que la notificación de
«mercancías aprehendidas, decomisadas o abandonadas» sigue el régimen aduanero.
La guía de evaluación del desempeño enlazaba a dian.gov.co bajo el rótulo
«Procuraduría General de la Nación — normograma».

Nada de eso pertenece al Técnico en Criminalística 4TC-17 de la PGN, adscrito a
la División de Gestión Humana. Las claves coinciden con el texto CRUDO de la
base, porque la lista se aplica antes de los reemplazos de identidad.

Lo detectó scripts/auditar-vocabulario-ajeno.py, que se escribió justamente
después de encontrar el mismo patrón en el curso del Técnico Investigador.
"""

DIAN = [
    # el cargo no custodia mercancías: proyecta actos de personal
    ('de contratación, custodia de mercancías y cobro coactivo',
     'de contratación, régimen disciplinario y cobro coactivo'),
    ('En los Días 9 a 16 estudiaste contratación, custodia de mercancías, almacenamiento, '
     'infraestructura, SIIF y la Constitución.',
     'En los días anteriores estudiaste el Estado y la función pública, la estructura de la '
     'Procuraduría, el modelo de gestión y la Constitución aplicada a la función pública.'),
    ('la 1 y la 4 (etapas de contratación y seguimiento de contratos), la 2 (notificación, '
     'comunicación, publicación y ejecutoria), la 7 (actos de ingreso, disposición y egreso '
     'de mercancías) y la 11 (las asignadas).',
     'la proyección de los actos administrativos de personal, su notificación, comunicación, '
     'publicación y ejecutoria, y el manejo de los registros y expedientes que los soportan.'),
    ('la contratación estatal, el cobro coactivo, la disposición de mercancías y el régimen '
     'tributario y aduanero',
     'la contratación estatal, el cobro coactivo y el régimen disciplinario'),
    ('(contratación, cobro coactivo, disposición de mercancías)',
     '(contratación, cobro coactivo, régimen disciplinario)'),
    ('Reclamación contractual, devolución de un bien, solicitud de entrega de mercancía a un tercero.',
     'Reclamación contractual, devolución de un documento, solicitud de copias de una historia laboral.'),
    ('En la gestión de mercancías aprehendidas, decomisadas o abandonadas y de bienes embargados '
     'o adjudicados, la notificación y los recursos siguen primero el régimen aduanero o '
     'tributario que corresponda.',
     'En la actuación disciplinaria, la notificación y los recursos siguen primero el Código '
     'General Disciplinario, que es la norma especial de la materia.'),
    ('el procedimiento propio de la DIAN regula', 'el procedimiento propio de la entidad regula'),
    ('(tributaria, aduanera, contractual, disciplinaria)', '(contractual, disciplinaria, pensional)'),
    ('y la materia tributaria y aduanera tiene otros',
     'y la materia disciplinaria tiene el suyo en el Código General Disciplinario'),
    # enlace que decía PGN y apuntaba a la DIAN
    ('https://www.dian.gov.co/', 'https://www.procuraduria.gov.co/'),
    ('dian.gov.co', 'procuraduria.gov.co'),
]
