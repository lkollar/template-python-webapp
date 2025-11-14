import { defineConfig } from 'vite';

export default defineConfig({
  server: {
    port: {{ cookiecutter.frontend_port }},
    proxy: {
      '/api': {
        target: 'http://localhost:{{ cookiecutter.backend_port }}',
        changeOrigin: true,
      },
    },
  },
  build: {
    outDir: '../backend/static',
    emptyOutDir: true,
  },
});
