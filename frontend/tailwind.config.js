/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        navy: { DEFAULT: '#1F3864', light: '#2A4A7F', dark: '#152849' },
        teal: { DEFAULT: '#1D9E75', light: '#E8F5F0', dark: '#157A5A' },
        amber: { DEFAULT: '#EF9F27', light: '#FEF3DC', dark: '#C8820F' },
      },
      fontFamily: { sans: ['Inter', 'system-ui', 'sans-serif'] },
    }
  },
  plugins: []
}
