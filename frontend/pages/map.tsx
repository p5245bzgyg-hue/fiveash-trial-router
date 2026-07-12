import dynamic from 'next/dynamic';
import Head from 'next/head';
import '../styles/map.css';

const MapExplorer = dynamic(() => import('../components/MapExplorer'), { ssr: false });

export default function MapPage() {
  return (
    <>
      <Head>
        <title>Map — FiveAsh</title>
      </Head>
      <main style={{ height: '100vh' }}>
        <MapExplorer />
      </main>
    </>
  );
}
