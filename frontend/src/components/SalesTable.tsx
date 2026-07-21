import { useEffect, useState } from 'react';
import { getSales, type Sale } from '../api/sales';
import styles from './SalesTable.module.css';

export default function SalesTable() {
  const [sales, setSales] = useState<Sale[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [page, setPage] = useState(1);
  const [totalCount, setTotalCount] = useState(0);
  const PAGE_SIZE = 20;

  // TODO (candidate — bonus): add a search state and debounce it
  // const [search, setSearch] = useState('');
  // const debouncedSearch = /* TODO: debounce search here */;

  useEffect(() => {
    setLoading(true);
    setError(null);
    getSales({ page /*, search: debouncedSearch */ })
      .then((data) => {
        setSales(data.results);
        setTotalCount(data.count);
      })
      .catch((err) => setError(err.message ?? 'Failed to fetch sales.'))
      .finally(() => setLoading(false));
  }, [page /*, debouncedSearch */]);

  if (loading) return <p>Loading sales…</p>;
  if (error) return <p style={{ color: 'red' }}>Error: {error}</p>;

  const totalPages = Math.ceil(totalCount / PAGE_SIZE);

  return (
    <div className={styles.container}>
      <h2 className={styles.title}>Sales ({totalCount} total)</h2>

      {/* TODO (candidate — bonus): wire this input to the search state above */}
      <input
        type="text"
        placeholder="Search by product name…"
        disabled
        style={{ marginBottom: '1rem', padding: '0.4rem 0.75rem', width: '260px', opacity: 0.5 }}
      />

      <table className={styles.table}>
        <thead>
          <tr>
            <th>ID</th>
            <th>Product</th>
            <th>Category</th>
            <th>Region</th>
            <th>Date</th>
            <th className={styles.numeric}>Qty</th>
            <th className={styles.numeric}>Unit Price</th>
            <th className={styles.numeric}>Total</th>
          </tr>
        </thead>
        <tbody>
          {sales.map((s) => (
            <tr key={s.id}>
              <td>{s.id}</td>
              <td>{s.product}</td>
              <td>{s.category}</td>
              <td>{s.region}</td>
              <td>{s.date}</td>
              <td className={styles.numeric}>{s.quantity}</td>
              <td className={styles.numeric}>€{s.unit_price}</td>
              <td className={styles.numeric}>€{s.total}</td>
            </tr>
          ))}
        </tbody>
      </table>
      <div className={styles.pagination}>
        <button className={styles.pageBtn} onClick={() => setPage((p) => Math.max(1, p - 1))} disabled={page === 1}>
          ← Prev
        </button>
        <span className={styles.pageInfo}>
          Page {page} / {totalPages}
        </span>
        <button className={styles.pageBtn} onClick={() => setPage((p) => Math.min(totalPages, p + 1))} disabled={page === totalPages}>
          Next →
        </button>
      </div>
    </div>
  );
}
