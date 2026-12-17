/**
 * Relevamiento El Renuevo: al escribir o pegar en Varones/Mujeres,
 * pasa el texto a MAYÚSCULAS y devuelve el formato original de la celda.
 * Disparador simple onEdit: no necesita autorización.
 */
const HOJAS = ['Varones', 'Mujeres'];
const PRIMERA_FILA = 4;          // los datos empiezan en la fila 4
const COL_EDAD = 4;              // D: fórmula de edad, no se toca
const CENTRADAS = [3, 9, 10, 11]; // fecha, viene con familia, año, bautizado

function onEdit(e) {
  const r = e.range;
  const hoja = r.getSheet();
  if (HOJAS.indexOf(hoja.getName()) === -1) return;
  if (r.getLastRow() < PRIMERA_FILA) return;

  const fila0 = Math.max(r.getRow(), PRIMERA_FILA);
  const filas = r.getLastRow() - fila0 + 1;
  const col0 = r.getColumn();
  const cols = Math.min(r.getLastColumn(), 14) - col0 + 1;
  if (cols < 1) return;

  const rango = hoja.getRange(fila0, col0, filas, cols);
  const valores = rango.getValues();

  for (let i = 0; i < filas; i++) {
    for (let j = 0; j < cols; j++) {
      const col = col0 + j;
      if (col === COL_EDAD) continue;
      const celda = hoja.getRange(fila0 + i, col);
      const v = valores[i][j];
      if (typeof v === 'string' && v !== v.toUpperCase()) celda.setValue(v.toUpperCase());
      // formato original
      celda.setFontFamily('Arial').setFontSize(14).setFontWeight('normal')
        .setFontStyle('normal').setFontLine('none').setFontColor('#000000')
        .setBackground(null).setVerticalAlignment('middle').setWrap(true)
        .setHorizontalAlignment(CENTRADAS.indexOf(col) !== -1 ? 'center' : 'left');
      if (col === 3) celda.setNumberFormat('dd/mm/yyyy');
      if (col === 5) celda.setNumberFormat('@');
    }
  }
}
