import type { SalesSummaryItem } from '../api/sales';

interface Props {
  /** Summary data returned from GET /api/sales/summary/ */
  data: SalesSummaryItem[];
}

/**
 * TODO (candidate): implement this component.
 *
 * Tasks:
 * 1. Call `getSalesSummary()` from `src/api/sales.ts` to fetch summary data.
 *    Handle loading and error states (see SalesTable.tsx for the pattern).
 * 2. Render a <BarChart> from `recharts` showing total_revenue per category.
 *    Suggested recharts components: BarChart, Bar, XAxis, YAxis, Tooltip, CartesianGrid.
 *
 * The parent (App.tsx) will mount this component below <SalesTable />.
 */
export default function SalesChart({ data }: Props) {
  // TODO (candidate): implement chart
  // Remove the placeholder below and replace with a recharts BarChart.
  return (
    <div>
      <h2>Revenue by Category</h2>
      <p style={{ color: '#888' }}>
        [Chart not yet implemented — this is your task!]
      </p>
      {/* Hint: data is already typed as SalesSummaryItem[] — use it as recharts data prop */}
      {/* Hint: <BarChart width={600} height={300} data={data}> ... </BarChart> */}
    </div>
  );
}
