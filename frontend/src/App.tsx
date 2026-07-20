import SalesChart from './components/SalesChart';
import SalesTable from './components/SalesTable';

function App() {
  return (
    <div style={{ maxWidth: 1100, margin: '2rem auto', padding: '0 1rem', fontFamily: 'sans-serif' }}>
      <h1>Sales Dashboard</h1>

      {/* DONE: fetches and renders the paginated sales list */}
      <SalesTable />

      <hr style={{ margin: '2rem 0' }} />

      {/*
        TODO (candidate): wire up SalesChart.
        1. In src/api/sales.ts, implement getSalesSummary() to call GET /api/sales/summary/.
        2. In SalesChart.tsx, fetch the summary and render a recharts BarChart.
        3. Pass the fetched data as the `data` prop (or let SalesChart fetch internally).
      */}
      <SalesChart data={[]} />
    </div>
  );
}

export default App;
