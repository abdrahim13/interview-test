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
}): Promise<PaginatedSales> {
  const response = await client.get<PaginatedSales>('/sales/', { params });
  return response.data;
}

// TODO (candidate): implement this call
// getSalesSummary should call GET /api/sales/summary/ and return SalesSummaryItem[]
export async function getSalesSummary(): Promise<SalesSummaryItem[]> {
  // TODO (candidate): implement this function
  // Hint: use client.get<SalesSummaryItem[]>('/sales/summary/')
  return [];
}
