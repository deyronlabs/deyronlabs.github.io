/** Câte știri apar pe o pagină de listă (acasă, /news/, teme, autor). */
export const PAGE_SIZE = 15;

export const pageCount = (total: number): number => Math.max(1, Math.ceil(total / PAGE_SIZE));

export const pageItems = <T>(items: T[], page: number): T[] => items.slice((page - 1) * PAGE_SIZE, page * PAGE_SIZE);

/** Pagina 1 rămâne la adresa listei; următoarele sunt la <listă>/page/N/. */
export const pageHref = (base: string, page: number): string => (page === 1 ? base : `${base}page/${page}/`);

/** Parametrii pentru paginile 2..N. */
export const extraPages = (total: number): number[] => Array.from({ length: pageCount(total) - 1 }, (_, i) => i + 2);
