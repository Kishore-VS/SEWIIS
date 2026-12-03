/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        neo: {
          bg: '#ebf0f7',
          surface: '#f0f4f9',
          card: '#f4f7fc',
          inset: '#e2e8f2',
          border: 'rgba(255, 255, 255, 0.8)',
          darkShadow: '#c8d3e2',
          lightShadow: '#ffffff',
          accent: '#059669',
        },
        brand: {
          50: '#ecfdf5',
          100: '#d1fae5',
          500: '#10b981',
          600: '#059669',
          700: '#047857',
        }
      },
      boxShadow: {
        'neo-sm': '3px 3px 7px #cad5e5, -3px -3px 7px #ffffff',
        'neo-md': '6px 6px 14px #cad5e5, -6px -6px 14px #ffffff',
        'neo-lg': '9px 9px 20px #c5d1e2, -9px -9px 20px #ffffff',
        'neo-inset': 'inset 3px 3px 6px #cad5e5, inset -3px -3px 6px #ffffff',
        'neo-inset-deep': 'inset 4px 4px 9px #c5d1e2, inset -4px -4px 9px #ffffff',
        'neo-glow-emerald': '0 0 16px rgba(16, 185, 129, 0.4)',
        'neo-glow-amber': '0 0 16px rgba(245, 158, 11, 0.4)',
        'neo-glow-red': '0 0 16px rgba(239, 68, 68, 0.4)',
      },
      borderRadius: {
        'neo': '16px',
        'neo-lg': '22px',
        'neo-sm': '10px',
      }
    },
  },
  plugins: [],
}
