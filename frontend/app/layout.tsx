import './globals.css';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'AgenticOS',
  description: 'Complete Claude logic clone for production-ready AI workflows.',
  themeColor: '#0f172a',
  icons: [
    { rel: 'icon', url: '/icon-192.png' },
    { rel: 'icon', url: '/icon-512.png' },
  ],
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <head>
        <link rel="manifest" href="/manifest.json" />
      </head>
      <body>{children}</body>
    </html>
  );
}
