import { defineConfig } from 'astro/config';
import react from '@astrojs/react';
// BASE lets the guide live under a path on another site, e.g. BASE=/property-taxes for atr.org/property-taxes
export default defineConfig({
  base: process.env.BASE || '/',
  trailingSlash: 'always',
  integrations: [react()],
  build: { format: 'directory' },
});
