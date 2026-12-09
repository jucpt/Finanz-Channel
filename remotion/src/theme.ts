import '@fontsource-variable/archivo/wdth.css';
import '@fontsource/ibm-plex-mono/500.css';
import '@fontsource/ibm-plex-mono/700.css';
import '@fontsource/caveat/700.css';
import {Format, Series} from './types';

export const BRAND = {
  name: 'NACHGERECHNET',
  handle: '@nachgerechnet',
};

export const C = {
  paper: '#F5F2EA',
  jein: '#B35C00',
  grid: '#C9D6E8',
  ink: '#121212',
  plus: '#0B7A4B',
  minus: '#D7261E',
  marker: '#FFE14D',
  muted: '#6B6B6B',
  night: '#141414',
  white: '#FFFFFF',
  akte: '#9E1B16',
  manila: '#EAD9B0',
};

export const F = {
  head: "'Archivo Variable', 'Archivo', sans-serif",
  mono: "'IBM Plex Mono', monospace",
  hand: "'Caveat', cursive",
};

// Safe zone: short 1080x1920 (top 300, right 150, bottom 420, left 60)
export const layout = (format: Format) =>
  format === 'short'
    ? {W: 1080, H: 1920, top: 300, right: 150, bottom: 420, left: 72, s: 1}
    : {W: 1920, H: 1080, top: 70, right: 140, bottom: 150, left: 140, s: 0.9};

export const seriesBg = (series: Series) => {
  switch (series) {
    case 'wasserfall': return {bg: C.night, fg: C.ink, onBg: C.white};
    case 'kaufkraft': return {bg: C.marker, fg: C.ink, onBg: C.ink};
    case 'mythos': return {bg: C.akte, fg: C.white, onBg: C.white};
    default: return {bg: C.paper, fg: C.ink, onBg: C.ink};
  }
};

export const fmt = (v: number, decimals = 0) =>
  v.toLocaleString('de-DE', {minimumFractionDigits: decimals, maximumFractionDigits: decimals});
