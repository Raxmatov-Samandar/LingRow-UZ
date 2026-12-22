import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { BrowserRouter } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import App from './App';
import './styles/globals.css';
import './i18n';

// A password-reset link (also the one the Android app sends) can land on any page
// of the site; the token is in the hash, so keep it and open the right page.
if (/type=recovery|error_code=otp_expired/.test(window.location.hash) && window.location.pathname !== '/reset-password') {
  window.history.replaceState(null, '', '/reset-password' + window.location.hash);
}

const queryClient = new QueryClient({
  defaultOptions: {
    queries: { staleTime: 60_000, refetchOnWindowFocus: false },
  },
});

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <BrowserRouter>
      <QueryClientProvider client={queryClient}>
        <App />
      </QueryClientProvider>
    </BrowserRouter>
  </StrictMode>
);

// Registered post-load so it never delays first paint. Prod-only -- a
// cached service worker fighting Vite's dev server is a classic footgun.
if ('serviceWorker' in navigator && import.meta.env.PROD) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('/sw.js').catch(() => {});
  });
}
