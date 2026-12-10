import React from 'react';
import {useCurrentFrame} from 'remotion';
import {C, F, fmt} from '../theme';
import {VProps, ease, useAppear, toneColor, Note} from './common';

const short = (v: number, unit = '€') => {
  const a = Math.abs(v);
  if (a >= 1e6) return `${fmt(v / 1e6, a >= 1e7 ? 0 : 1)} Mio. ${unit}`.trim();
  if (a >= 1e4) return `${fmt(v / 1e3, 0)}.000 ${unit}`.trim();
  return `${fmt(v, 0)} ${unit}`.trim();
};

const cut = (pts: number[][], xc: number) => {
  const out = pts.filter((p) => p[0] <= xc);
  const nxt = pts.find((p) => p[0] > xc);
  if (out.length && nxt) {
    const a = out[out.length - 1];
    const f = (xc - a[0]) / (nxt[0] - a[0]);
    out.push([xc, a[1] + (nxt[1] - a[1]) * f]);
  }
  return out;
};

export const LineChart: React.FC<VProps> = ({v, s, box, dur, series}) => {
  const frame = useCurrentFrame();
  const dark = series === 'mythos' || series === 'wasserfall';
  const ink = dark ? C.white : C.ink;
  const titleH = v.title ? 150 * s : 0;
  const W = box.W, H = Math.min(box.H - titleH - (v.note ? 110 * s : 0) - 110 * s, box.W * 1.1);
  const padL = 190 * s, padR = 30 * s, padT = 30 * s, padB = 110 * s;
  const all = v.series.flatMap((se: any) => se.points);
  const xMin = Math.min(...all.map((p: number[]) => p[0])), xMax = Math.max(...all.map((p: number[]) => p[0]));
  const rawMax = Math.max(...all.map((p: number[]) => p[1]));
  const nice = (m: number) => { const e = Math.pow(10, Math.floor(Math.log10(m))); const f = m / e; const st = f <= 2 ? 0.5 : f <= 5 ? 1 : 2; return {step: st * e, max: Math.ceil(m / (st * e)) * st * e}; };
  const nn = nice(rawMax * 1.04);
  const yMax = v.yMax ?? nn.max;
  const yMin = v.yMin ?? 0;
  const X = (x: number) => padL + ((x - xMin) / (xMax - xMin)) * (W - padL - padR);
  const Y = (y: number) => padT + (1 - (y - yMin) / (yMax - yMin)) * (H - padT - padB);
  const prog = ease(frame, 6, Math.max(20, dur * (v.drawShare ?? 0.7)));
  const xCut = xMin + (xMax - xMin) * prog;
  const ticks = v.yTicks ?? Array.from({length: Math.round((yMax - yMin) / nn.step) + 1}, (_, i) => yMin + i * nn.step).filter((_, i, arr) => arr.length <= 6 || i % 2 === 0);
  const xt = v.xTicks ?? [xMin, Math.round((xMin + xMax) / 2), xMax];
  const unit = v.unit ?? '€';
  const lbl = (y: number) => (v.yFormat === 'pct' ? `${fmt(y, 0)} %` : v.yFormat === 'plain' ? fmt(y, 0) : short(y, unit));
  return (
    <div style={{height: '100%', display: 'flex', flexDirection: 'column', justifyContent: 'center'}}>
      {v.title && <div style={{height: titleH, fontFamily: F.head, fontWeight: 850, fontSize: 60 * s, lineHeight: 1.08, color: ink}}>{v.title}</div>}
      <svg width={W} height={H} style={{overflow: 'visible'}}>
        {ticks.map((t: number, i: number) => (
          <g key={i}>
            <line x1={padL} x2={W - padR} y1={Y(t)} y2={Y(t)} stroke={dark ? '#444' : '#B9C6D8'} strokeWidth={2 * s} />
            <text x={padL - 16 * s} y={Y(t) + 12 * s} textAnchor="end" fontFamily={F.mono} fontWeight={500} fontSize={38 * s} fill={dark ? '#DDD' : '#333'}>{lbl(t)}</text>
          </g>
        ))}
        {xt.map((x: number, i: number) => (
          <text key={i} x={X(x)} y={H - padB + 52 * s} textAnchor={i === 0 ? 'start' : i === xt.length - 1 ? 'end' : 'middle'} fontFamily={F.mono} fontWeight={500} fontSize={38 * s} fill={dark ? '#DDD' : '#333'}>{v.xFormat ? v.xFormat.replace('{x}', String(x)) : x}</text>
        ))}
        {v.xLabel && (
          <text x={W - padR} y={H - padB + 86 * s} textAnchor="end" fontFamily={F.mono} fontWeight={500} fontSize={30 * s} fill={dark ? '#DDD' : '#333'}>{v.xLabel}</text>
        )}
        <line x1={padL} x2={W - padR} y1={Y(yMin)} y2={Y(yMin)} stroke={ink} strokeWidth={4 * s} />
        {v.series.map((se: any, si: number) => {
          const pts = cut(se.points, xCut);
          if (pts.length === 0) return null;
          const last = pts[pts.length - 1];
          const d = pts.map((p: number[], i: number) => `${i ? 'L' : 'M'}${X(p[0]).toFixed(1)},${Y(p[1]).toFixed(1)}`).join(' ');
          const col = se.color === 'plus' ? C.plus : se.color === 'minus' ? C.minus : se.color === 'muted' ? (dark ? '#DDD' : '#333') : se.color ?? ink;
          const area = se.fill ? `${d} L${X(last[0])},${Y(yMin)} L${X(pts[0][0])},${Y(yMin)} Z` : null;
          return (
            <g key={si}>
              {area && <path d={area} fill={col} opacity={0.14} />}
              <path d={d} fill="none" stroke={col} strokeWidth={(se.width ?? 9) * s} strokeLinejoin="round" strokeLinecap="round" strokeDasharray={se.dash ? `${18 * s} ${14 * s}` : undefined} />
              <circle cx={X(last[0])} cy={Y(last[1])} r={12 * s} fill={col} />
            </g>
          );
        })}
      </svg>
      <div style={{display: 'flex', flexWrap: 'wrap', gap: `${10 * s}px ${36 * s}px`, marginTop: 20 * s}}>
        {v.series.map((se: any, si: number) => {
          const pts = cut(se.points, xCut);
          const last = pts.length ? pts[pts.length - 1] : se.points[0];
          const col = se.color === 'plus' ? C.plus : se.color === 'minus' ? C.minus : se.color === 'muted' ? (dark ? '#DDD' : '#333') : se.color ?? ink;
          return (
            <div key={si} style={{fontFamily: F.head, fontWeight: 700, fontSize: 40 * s, color: ink, display: 'flex', gap: 14 * s, alignItems: 'center'}}>
              <span style={{width: 34 * s, height: 12 * s, background: col, display: 'inline-block'}} />
              {se.name}: <span style={{color: col, fontWeight: 900, fontVariantNumeric: 'tabular-nums'}}>{v.yFormat === 'pct' ? `${fmt(last[1], 1)} %` : `${fmt(last[1], 0)} ${unit}`}</span>
            </div>
          );
        })}
      </div>
      {v.note && <div style={{marginTop: 24 * s}}><Note s={s} delay={Math.round(dur * 0.7)} color={dark ? C.marker : C.minus}>{v.note}</Note></div>}
    </div>
  );
};

export const Waterfall: React.FC<VProps> = ({v, s, box, dur, series}) => {
  const frame = useCurrentFrame();
  const items = v.items as {label: string; value: number; kind: string}[];
  const n = items.length;
  const per = Math.max(8, Math.min(26, (dur * 0.72) / n));
  const max = Math.max(...items.map((i) => Math.abs(i.value)), v.max ?? 0);
  let run = 0;
  const rows = items.map((it) => {
    let a = 0, b = 0;
    if (it.kind === 'start' || it.kind === 'total') { a = 0; b = it.value; run = it.value; }
    else if (it.kind === 'minus') { a = run - Math.abs(it.value); b = run; run = a; }
    else { a = run; b = run + it.value; run = b; }
    return {...it, a, b};
  });
  const unit = v.unit ?? '€';
  const dec = v.decimals ?? 0;
  const rowH = Math.min(118 * s, (box.H - 260 * s) / n);
  const barW = Math.min(box.W, (v.width ?? 800) * s) - 72 * s;
  return (
    <div style={{height: '100%', display: 'flex', flexDirection: 'column', justifyContent: 'center'}}>
      <div style={{transform: 'rotate(-1.2deg)', alignSelf: 'center', width: Math.min(box.W, (v.width ?? 800) * s), boxShadow: '0 20px 40px rgba(0,0,0,0.45)'}}>
      <div style={{background: C.paper, padding: `${36 * s}px ${36 * s}px ${30 * s}px`, position: 'relative'}}>
        {v.title && <div style={{fontFamily: F.mono, fontWeight: 700, fontSize: 38 * s, textAlign: 'center', borderBottom: `${3 * s}px dashed ${C.ink}`, paddingBottom: 14 * s, marginBottom: 14 * s}}>{v.title}</div>}
        {rows.map((r, i) => {
          const t = ease(frame, 4 + i * per, 4 + i * per + 12);
          const col = r.kind === 'minus' ? C.minus : r.kind === 'plus' ? C.plus : C.ink;
          const left = (Math.min(r.a, r.b) / max) * barW;
          const width = (Math.abs(r.b - r.a) / max) * barW * t;
          const total = r.kind === 'total';
          return (
            <div key={i} style={{height: rowH, opacity: t > 0 ? 1 : 0, borderTop: total ? `${4 * s}px solid ${C.ink}` : undefined, paddingTop: total ? 6 * s : 0}}>
              <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: F.mono, fontWeight: total ? 700 : 500, fontSize: Math.min((v.size ?? 40) * s, rowH * 0.46), lineHeight: 1.15, color: C.ink}}>
                <span>{r.label}</span>
                <span style={{color: col, whiteSpace: 'nowrap'}}>{r.kind === 'minus' ? '− ' : r.kind === 'plus' ? '+ ' : ''}{fmt(Math.abs(r.value) * t, dec)} {unit}</span>
              </div>
              <div style={{position: 'relative', height: rowH * 0.26, marginTop: rowH * 0.04}}>
                <div style={{position: 'absolute', left, width, top: 0, bottom: 0, background: total ? C.marker : col, border: total ? `${3 * s}px solid ${C.ink}` : undefined}} />
              </div>
            </div>
          );
        })}
      </div>
      <div style={{height: 22 * s, background: `linear-gradient(135deg, ${C.paper} 33%, transparent 33%) 0 0 / ${44 * s}px 100%, linear-gradient(225deg, ${C.paper} 33%, transparent 33%) 0 0 / ${44 * s}px 100%`, backgroundRepeat: 'repeat-x'}} />
      </div>
      {v.note && <div style={{marginTop: 30 * s}}><Note s={s} delay={Math.round(4 + n * per)} color={series === 'wasserfall' ? C.marker : C.minus}>{v.note}</Note></div>}
    </div>
  );
};

export const Bars: React.FC<VProps> = ({v, s, box, dur, series}) => {
  const frame = useCurrentFrame();
  const dark = series === 'mythos' || series === 'wasserfall';
  const ink = dark ? C.white : C.ink;
  const items = v.items as {label: string; value: number; tone?: string; highlight?: boolean}[];
  const max = v.max ?? Math.max(...items.map((i) => i.value));
  const per = Math.max(6, Math.min(20, (dur * 0.6) / items.length));
  const dec = v.decimals ?? 0;
  return (
    <div style={{height: '100%', display: 'flex', flexDirection: 'column', justifyContent: 'center', gap: 22 * s}}>
      {v.title && <div style={{fontFamily: F.head, fontWeight: 850, fontSize: 60 * s, lineHeight: 1.08, color: ink, marginBottom: 16 * s}}>{v.title}</div>}
      {items.map((it, i) => {
        const t = ease(frame, 4 + i * per, 20 + i * per);
        const col = it.tone ? toneColor(it.tone) : it.highlight ? (dark ? C.marker : C.ink) : '#9A9A9A';
        return (
          <div key={i}>
            <div style={{display: 'flex', justifyContent: 'space-between', fontFamily: F.head, fontWeight: it.highlight ? 800 : 600, fontSize: (v.size ?? 40) * s, color: ink}}>
              <span>{it.label}</span><span style={{fontVariantNumeric: 'tabular-nums', whiteSpace: 'nowrap'}}>{v.prefix ?? ''}{fmt(it.value * t, dec)}{v.suffix ?? ''}</span>
            </div>
            <div style={{height: 34 * s, marginTop: 6 * s, background: dark ? '#2A2A2A' : 'rgba(0,0,0,0.06)'}}>
              <div style={{height: '100%', width: `${(it.value / max) * 100 * t}%`, background: col}} />
            </div>
          </div>
        );
      })}
      {v.note && <div style={{marginTop: 20 * s}}><Note s={s} delay={Math.round(dur * 0.6)} color={dark ? C.marker : C.minus}>{v.note}</Note></div>}
    </div>
  );
};
