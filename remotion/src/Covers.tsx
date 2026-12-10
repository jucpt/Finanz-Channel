import React from 'react';
import {AbsoluteFill} from 'remotion';
import {C, F, BRAND, seriesBg} from './theme';

export type CoverProps = {series: string; kicker?: string; title: string; big?: string; bigTone?: 'minus' | 'plus' | 'ink'; verdict?: string; sub?: string};

const Bg: React.FC<{series: string; scale?: number}> = ({series, scale = 1}) => {
  const b = seriesBg(series as any);
  if (series === 'wachstum' || series === 'basics')
    return <AbsoluteFill style={{background: b.bg, backgroundImage: `linear-gradient(${C.grid} 2px, transparent 2px), linear-gradient(90deg, ${C.grid} 2px, transparent 2px)`, backgroundSize: `${54 * scale}px ${54 * scale}px`}} />;
  if (series === 'kaufkraft')
    return <AbsoluteFill style={{background: b.bg}}><AbsoluteFill style={{background: 'repeating-linear-gradient(-45deg, rgba(0,0,0,0.04) 0 22px, transparent 22px 44px)'}} /></AbsoluteFill>;
  if (series === 'wasserfall') return <AbsoluteFill style={{background: `radial-gradient(circle at 50% 35%, #2A2A2A 0%, ${C.night} 70%)`}} />;
  return <AbsoluteFill style={{background: C.akte}}><AbsoluteFill style={{background: 'radial-gradient(circle at 30% 20%, rgba(255,255,255,0.12), transparent 55%), repeating-linear-gradient(90deg, rgba(0,0,0,0.05) 0 3px, transparent 3px 9px)'}} /></AbsoluteFill>;
};

const fgOf = (series: string) => (series === 'wasserfall' || series === 'mythos' ? C.white : C.ink);
const tone = (t: CoverProps['bigTone'], series: string) => (t === 'minus' ? (series === 'mythos' ? C.marker : C.minus) : t === 'plus' ? C.plus : fgOf(series));

const Logo: React.FC<{size: number; inverse?: boolean}> = ({size, inverse}) => (
  <div style={{display: 'flex', alignItems: 'center', gap: size * 0.25}}>
    <div style={{width: size, height: size, background: C.marker, border: `${size * 0.06}px solid ${C.ink}`, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: 'rotate(-4deg)',
      fontFamily: F.head, fontWeight: 900, fontSize: size * 0.95, lineHeight: 1, color: C.ink, paddingBottom: size * 0.08}}>=</div>
    <div style={{fontFamily: F.head, fontWeight: 900, fontStretch: '115%', fontSize: size * 0.42, color: inverse ? C.white : C.ink, letterSpacing: 1}}>{BRAND.name}.</div>
  </div>
);

const Stamp: React.FC<{text: string; size: number}> = ({text, size}) => {
  const col = text === 'STIMMT' ? C.plus : text === 'FALSCH' ? C.minus : C.jein;
  return <div style={{display: 'inline-block', border: `${size * 0.1}px solid ${col}`, color: col, background: 'rgba(234,217,176,0.95)', fontFamily: F.head, fontWeight: 900, fontStretch: '120%',
    fontSize: size, padding: `0 ${size * 0.3}px`, transform: 'rotate(-9deg)'}}>{text}</div>;
};

// 1080x1920 · Safe-Zone oben 300, rechts 150, unten 420
export const Cover: React.FC<CoverProps> = (p) => {
  const fg = fgOf(p.series);
  return (
    <AbsoluteFill>
      <Bg series={p.series} />
      <div style={{position: 'absolute', left: 72, right: 150, top: 300, bottom: 420, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 44}}>
        {p.kicker && <div style={{alignSelf: 'flex-start', background: C.marker, color: C.ink, fontFamily: F.mono, fontWeight: 700, fontSize: 40, padding: '6px 18px', border: `3px solid ${C.ink}`}}>{p.kicker}</div>}
        <div style={{fontFamily: F.head, fontWeight: 900, fontStretch: '108%', fontSize: 112, lineHeight: 1.0, color: fg, textWrap: 'balance' as any}}>{p.title}</div>
        {p.big && <div style={{fontFamily: F.head, fontWeight: 900, fontStretch: '115%', fontSize: 168, lineHeight: 0.95, color: tone(p.bigTone, p.series), whiteSpace: 'nowrap'}}>{p.big}</div>}
        {p.verdict && <div><Stamp text={p.verdict} size={110} /></div>}
        {p.sub && <div style={{fontFamily: F.hand, fontWeight: 700, fontSize: 66, color: p.series === 'mythos' ? C.marker : C.minus, transform: 'rotate(-2deg)'}}>{p.sub}</div>}
      </div>
      <div style={{position: 'absolute', left: 72, top: 200}}><Logo size={64} inverse={fg === C.white} /></div>
    </AbsoluteFill>
  );
};

// 1920x1080 Thumbnail
export const Thumb: React.FC<CoverProps> = (p) => {
  const fg = fgOf(p.series);
  return (
    <AbsoluteFill>
      <Bg series={p.series} scale={1.3} />
      <div style={{position: 'absolute', left: 90, top: 80, right: 90, bottom: 150, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 30}}>
        {p.kicker && <div style={{alignSelf: 'flex-start', background: C.marker, color: C.ink, fontFamily: F.mono, fontWeight: 700, fontSize: 46, padding: '6px 20px', border: `4px solid ${C.ink}`}}>{p.kicker}</div>}
        <div style={{fontFamily: F.head, fontWeight: 900, fontStretch: '112%', fontSize: 150, lineHeight: 0.98, color: fg, maxWidth: 1350}}>{p.title}</div>
        {p.big && <div style={{fontFamily: F.head, fontWeight: 900, fontStretch: '118%', fontSize: 200, lineHeight: 0.9, color: tone(p.bigTone, p.series), whiteSpace: 'nowrap'}}>{p.big}</div>}
      </div>
      {p.verdict && <div style={{position: 'absolute', right: 110, top: 120}}><Stamp text={p.verdict} size={130} /></div>}
      <div style={{position: 'absolute', right: 90, bottom: 60}}><Logo size={80} inverse={fg === C.white} /></div>
    </AbsoluteFill>
  );
};

// 800x800 Profilbild (wird rund beschnitten → Inhalt zentral)
export const Profile: React.FC = () => (
  <AbsoluteFill style={{background: C.marker, alignItems: 'center', justifyContent: 'center'}}>
    <div style={{fontFamily: F.head, fontWeight: 900, fontSize: 560, lineHeight: 1, color: C.ink, transform: 'rotate(-4deg)', marginTop: -40}}>=</div>
  </AbsoluteFill>
);

// 2560x1440 YouTube-Banner · sicherer Bereich mittig 1546x423
export const Banner: React.FC = () => (
  <AbsoluteFill style={{background: C.paper, backgroundImage: `linear-gradient(${C.grid} 3px, transparent 3px), linear-gradient(90deg, ${C.grid} 3px, transparent 3px)`, backgroundSize: '72px 72px'}}>
    <div style={{position: 'absolute', left: (2560 - 1546) / 2, top: (1440 - 423) / 2, width: 1546, height: 423, display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 26}}>
      <Logo size={150} />
      <div style={{display: 'flex', gap: 30, alignItems: 'center', marginLeft: 8}}>
        <div style={{background: C.marker, fontFamily: F.head, fontWeight: 850, fontSize: 64, padding: '4px 22px', border: `4px solid ${C.ink}`}}>Zahlen statt Meinung.</div>
        <div style={{fontFamily: F.mono, fontWeight: 700, fontSize: 40, color: C.ink}}>Shorts Mo–Sa · Langvideo So</div>
      </div>
    </div>
  </AbsoluteFill>
);
