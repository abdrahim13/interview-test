import client from './client';

export interface Sale {
  id: number;
  product: string;
  category: string;
  region: string;
  date: string;          // ISO date string, e.g. "2024-03-15"
  quantity: number;
  unit_price: string;    // DRF serialises DecimalField as string
  total: string;
}

export interface PaginatedSales {
  count: number;
  next: string | null;
  previous: string | null;
  results: Sale[];
}

export interface SalesSummaryItem {
  category: string;
  total_revenue: number;
  total_quantity: number;
}

/** Fetch a paginated list of sales, with optional category / region filters. */
export async function getSales(params?: {
  category?: string;
  region?: string;
  page?: number;
  /** Product name substring — passed as ?search= to the backend. */
  search?: string;
}): Promise<PaginatedSales> {
  const response = await client.get<PaginatedSales>('/sales/', { params });
  return response.data;
}



// TODO (candidate): implement this call
// getSalesSummary should call GET /api/sales/summary/ and return SalesSummaryItem[]
export async function getSalesSummary(): Promise<SalesSummaryItem[]> {
  // TODO (candidate): implement this function
  return [];
}






// ------- BONUS  -------
// TODO (candidate — bonus): implement product search
// searchProducts should call GET /api/sales/?search=<query> and return PaginatedSales.
// Hint: debounce the caller so you don't fire a request on every keystroke.
export async function searchProducts(_query: string): Promise<PaginatedSales> {
  // TODO (candidate): implement this function
  // Hint: return getSales({ search: _query })
  return { count: 0, next: null, previous: null, results: [] };
}