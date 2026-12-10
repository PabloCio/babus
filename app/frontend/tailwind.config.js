import typography from '@tailwindcss/typography'

/** @type {import('tailwindcss').Config} */
export default {
    content: ['./index.html', './src/**/*.{vue,js}'],
    darkMode: 'class',
    theme: {
        extend: {
            fontFamily: {
                sans: ['Roboto', 'system-ui', 'sans-serif'],
                display: ['Montserrat', 'system-ui', 'sans-serif'],
            },
            colors: {
                surface: {
                    DEFAULT: '#FFFFFF',
                    secondary: '#F4F6F9',
                    tertiary: '#E8EDF4',
                    border: '#D1D9E6',
                },
                // Teal — spirale cyan du logo
                accent: {
                    DEFAULT: '#4DB8B8',
                    hover: '#3DA8A8',
                    light: '#7FCFCF',
                },
                // Navy — bleu nuit dominant du logo
                navy: {
                    DEFAULT: '#1B3A5C',
                    light: '#2A5280',
                },
                // Coral — spirale orange du logo
                cta: {
                    DEFAULT: '#E8845A',
                    hover: '#D5704A',
                },
                text: {
                    primary: '#1B3A5C',
                    secondary: '#4A6070',
                    muted: '#8FA0B0',
                },
            },
        },
    },
    plugins: [typography],
}
