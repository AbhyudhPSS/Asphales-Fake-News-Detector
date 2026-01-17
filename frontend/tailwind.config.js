/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          DEFAULT: '#00d4aa',
          dark: '#00b894',
          darker: '#00a085',
        },
        dark: {
          bg: '#1a1a2e',
          card: '#1e1e2e',
          border: '#2a2a3e',
          text: '#b0b0b0',
        },
      },
      backgroundImage: {
        'gradient-dark': 'linear-gradient(135deg, #1a1a2e 0%, #16213e 100%)',
        'gradient-header': 'linear-gradient(135deg, #0f3460 0%, #16213e 100%)',
        'gradient-button': 'linear-gradient(135deg, #00d4aa 0%, #00b894 100%)',
      },
    },
  },
  plugins: [],
}
