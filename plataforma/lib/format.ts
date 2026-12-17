/**
 * Utilidades de normalización de texto para Ascenso Público.
 * Regla: el usuario escribe como quiera, el sistema lo organiza bonito.
 */

/** Palabras que en español van en minúscula dentro de un nombre o un cargo. */
const CONEXIONES = new Set([
  "de", "del", "la", "las", "el", "los", "en", "y", "e", "o", "u",
  "a", "al", "para", "por", "con",
]);

/**
 * Convierte texto a Title Case (primera letra de cada palabra en mayúscula).
 * Maneja tildes y caracteres especiales del español.
 * Ejemplo: "JULIO CESAR" → "Julio Cesar", "juan pablo" → "Juan Pablo"
 *
 * Tres casos que la versión anterior estropeaba, y que el cliente veía en la
 * página de su propio curso, que es lo primero que abre:
 *
 * 1. El código del empleo. "Profesional Universitario 3PU-15" se mostraba como
 *    "3pu-15", y "4TI-15" como "4ti-15". El código es la identificación oficial
 *    del cargo en la convocatoria: cualquier palabra con un dígito se respeta
 *    tal cual.
 * 2. El número romano del grado. "GESTOR II" quedaba en "Gestor Ii" y
 *    "Analista IV" en "Analista Iv". Se escriben en mayúscula; además, cuando
 *    está tecleado con ele minúscula —"Analista l", "GESTOR lll", que es como
 *    venía de la administración— se lee como el romano que quiso escribirse.
 * 3. Las preposiciones. "Técnico en Criminalística" salía como "Técnico En
 *    Criminalística".
 *
 * Los espacios repetidos también se juntan: "Técnico Investigador  4TI-15"
 * llevaba dos.
 */
export function toTitleCase(text: string): string {
  if (!text) return "";
  const palabras = text.trim().split(/\s+/);
  return palabras
    .map((palabra, i) => {
      // Un código de empleo (3PU-15, 4TC-17, 1AS-19) va tal cual.
      if (/\d/.test(palabra)) return palabra.toUpperCase();
      // Grado en números romanos, incluso tecleado con eles minúsculas.
      if (/^[ilv]{1,4}$/i.test(palabra)) return palabra.toUpperCase().replace(/L/g, "I");
      const baja = palabra.toLowerCase();
      if (i > 0 && CONEXIONES.has(baja)) return baja;
      // Se capitaliza cada tramo, para apellidos compuestos con guion.
      return baja.replace(/(^|-)([^\s-])/g, (_m, sep, letra) => sep + letra.toUpperCase());
    })
    .join(" ");
}

/**
 * Normaliza nombre completo (nombres + apellidos) para mostrar.
 * Ejemplo: toDisplayName("julio cesar", "deavila perez") → "Julio Cesar Deávila Perez"
 */
export function toDisplayName(nombres: string, apellidos: string): string {
  const n = toTitleCase(nombres);
  const a = toTitleCase(apellidos);
  return [n, a].filter(Boolean).join(" ");
}

/**
 * Normaliza el nombre del cargo para mostrar en tarjetas y perfil.
 * Ejemplo: "TECNICO ADMINISTRATIVO" → "Técnico Administrativo"
 */
export function normalizeCargo(cargo: string): string {
  return toTitleCase(cargo);
}
