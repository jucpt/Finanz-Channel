import React from 'react';
import {useCurrentFrame, interpolate} from 'remotion';
import {C, F, fmt} from '../theme';
import {VProps, useAppear, Count, toneColor, Kicker, Note, ease} from './common';

const fg = (series: string) => (series === 'mythos' || series === 'wasserfall' ? C.white : C.ink);

export const TitleCard: React.FC<VProps> = ({v, s, series}) => {
  const a = useAppear(2);
  const b = useAppear(10);
  return (
    <div style={{display: 'flex', flexDirection: 'column', justifyContent: 'center', height: '100%', gap: 36 * s}}>
      {v.kicker && <div style={{opacity: a}}><Kicker s={s}>{v.kicker}</Kicker></div>}
      <div style={{fontFamily: F.head, fontWeight: 850, fontStretch: '108%', fontSize: (v.size ?? 104) * s, lineHeight: 1.02, color: fg(series),
        transform: `translateY(${(1 - b) * 40}px)`, opacity: b, textWrap: 'balance' as any}}>{v.title}</div>
      {v.sub && <div style={{fontFamily: F.head, fontWeight: 500, fontSize: 48 * s, color: series === 'mythos' || series === 'wasserfall' ? '#CFCFCF' : C.muted, opacity: useAppear(22), lineHeight: 1.2}}>{v.sub}</div>}
      {v.note && <Note s={s} delay={30}>{v.note}</Note>}
    </div>
  );
};

export const BigNum: React.FC<VProps> = ({v, s, series, dur}) => {
  const a = useAppear(0);
  const col = toneColor(v.tone, fg(series));
  return (
    <div style={{display: 'flex', flexDirection: 'column', justifyContent: 'center', height: '100%', gap: 28 * s}}>
      <div style={{fontFamily: F.head, fontWeight: 700, fontSize: 52 * s, color: fg(series), opacity: a, lineHeight: 1.15}}>{v.label}</div>
      <div style={{fontFamily: F.head, fontWeight: 900, fontStretch: '115%', fontSize: (v.size ?? 170) * s, color: col, lineHeight: 0.95, whiteSpace: 'nowrap'}}>
        <Count value={v.value} from={v.from ?? 0} start={4} end={Math.min(dur * 0.55, 50)} decimals={v.decimals ?? 0} prefix={v.prefix ?? ''} suffix={v.suffix ?? ''} />
      </div>
      {v.sub && <div style={{fontFamily: F.head, fontWeight: 500, fontSize: 46 * s, color: series === 'mythos' || series === 'wasserfall' ? '#CFCFCF' : C.muted, opacity: useAppear(25), lineHeight: 1.25}}>{v.sub}</div>}
      {v.note && <Note s={s} delay={40}>{v.note}</Note>}
    </div>
  );
};

export const Compare: React.FC<VProps> = ({v, s, series, format}) => {
  const a = useAppear(0);
  const b = useAppear(14);
  const d = useAppear(32);
  const col = (side: any) => (
    <div style={{flex: 1, background: side.dark ? C.ink : C.white, color: side.dark ? C.white : C.ink, padding: 40 * s, border: `${5 * s}px solid ${C.ink}`, boxShadow: `${10 * s}px ${10 * s}px 0 ${C.ink}`}}>
      <div style={{fontFamily: F.head, fontWeight: 700, fontSize: 42 * s, opacity: 0.85}}>{side.label}</div>
      <div style={{fontFamily: F.head, fontWeight: 900, fontStretch: '112%', fontSize: (side.size ?? 112) * s, lineHeight: 1, marginTop: 18 * s, color: side.tone ? toneColor(side.tone) : undefined, whiteSpace: 'nowrap'}}>
        <Count value={side.value} start={side === v.left ? 6 : 20} end={side === v.left ? 36 : 50} decimals={side.decimals ?? 0} prefix={side.prefix ?? ''} suffix={side.suffix ?? ''} />
      </div>
      {side.sub && <div style={{fontFamily: F.head, fontWeight: 500, fontSize: 38 * s, marginTop: 14 * s, lineHeight: 1.2, opacity: 0.8}}>{side.sub}</div>}
    </div>
  );
  const vertical = format === 'short';
  return (
    <div style={{display: 'flex', flexDirection: 'column', justifyContent: 'center', height: '100%', gap: 40 * s}}>
      {v.title && <div style={{fontFamily: F.head, fontWeight: 800, fontSize: 60 * s, color: fg(series), lineHeight: 1.1}}>{v.title}</div>}
      <div style={{display: 'flex', flexDirection: vertical ? 'column' : 'row', gap: 40 * s}}>
        <div style={{opacity: a, transform: `translateX(${(1 - a) * -60}px)`, display: 'flex'}}>{col(v.left)}</div>
        <div style={{opacity: b, transform: `translateX(${(1 - b) * 60}px)`, display: 'flex'}}>{col(v.right)}</div>
      </div>
      {v.delta && <div style={{opacity: d}}><Kicker s={s * 1.2} bg={v.deltaTone === 'plus' ? C.plus : C.minus} color={C.white}>{v.delta}</Kicker></div>}
    </div>
  );
};

export const Myth: React.FC<VProps> = ({v, s}) => {
  const frame = useCurrentFrame();
  const a = useAppear(0);
  const stamp = useAppear(26, 10);
  const f = useAppear(44);
  const vc = v.verdict === 'STIMMT' ? C.plus : v.verdict === 'JEIN' ? '#E08A00' : C.minus;
  return (
    <div style={{display: 'flex', flexDirection: 'column', justifyContent: 'center', height: '100%', gap: 44 * s}}>
      <div style={{position: 'relative', background: C.paper, color: C.ink, padding: `${44 * s}px ${44 * s}px`, opacity: a, transform: `rotate(-1deg) translateY(${(1 - a) * 30}px)`}}>
        <div style={{fontFamily: F.mono, fontWeight: 700, fontSize: 34 * s, color: C.muted}}>MYTHOS</div>
        <div style={{fontFamily: F.head, fontWeight: 800, fontSize: (v.mythSize ?? 66) * s, lineHeight: 1.1, marginTop: 12 * s}}>„{v.myth}“</div>
        <div style={{position: 'absolute', right: -10 * s, bottom: -50 * s, transform: `rotate(-12deg) scale(${interpolate(stamp, [0, 1], [2.2, 1])})`, opacity: stamp,
          border: `${8 * s}px solid ${vc}`, color: vc, fontFamily: F.head, fontWeight: 900, fontStretch: '120%', fontSize: 84 * s, padding: `${4 * s}px ${24 * s}px`, background: 'rgba(245,242,234,0.85)'}}>{v.verdict}</div>
      </div>
      <div style={{opacity: f, transform: `translateY(${(1 - f) * 30}px)`, color: C.white}}>
        <div style={{fontFamily: F.mono, fontWeight: 700, fontSize: 34 * s, color: C.marker}}>FAKT</div>
        <div style={{fontFamily: F.head, fontWeight: 600, fontSize: (v.factSize ?? 54) * s, lineHeight: 1.2, marginTop: 10 * s}}>{v.fact}</div>
      </div>
    </div>
  );
};

export const Steps: React.FC<VProps> = ({v, s, series, dur}) => {
  const frame = useCurrentFrame();
  const n = v.lines.length;
  const per = Math.max(8, Math.min(24, (dur * 0.7) / n));
  const dark = series === 'mythos' || series === 'wasserfall';
  return (
    <div style={{display: 'flex', flexDirection: 'column', justifyContent: 'center', height: '100%'}}>
      <div style={{background: dark ? C.paper : C.white, border: `${4 * s}px solid ${C.ink}`, padding: 40 * s, color: C.ink}}>
        {v.title && <div style={{fontFamily: F.head, fontWeight: 800, fontSize: 48 * s, marginBottom: 20 * s}}>{v.title}</div>}
        {v.lines.map((l: any, i: number) => {
          const t = ease(frame, 4 + i * per, 4 + i * per + 10);
          const total = l.total;
          return (
            <div key={i} style={{display: 'flex', justifyContent: 'space-between', gap: 24 * s, opacity: t, transform: `translateX(${(1 - t) * 30}px)`,
              fontFamily: F.mono, fontWeight: total ? 700 : 500, fontSize: (v.size ?? 40) * s, lineHeight: 1.45, borderTop: total ? `${4 * s}px solid ${C.ink}` : undefined,
              marginTop: total ? 10 * s : 0, paddingTop: total ? 8 * s : 0, background: total && t > 0.9 ? C.marker : undefined}}>
              <span>{l.t}</span>{l.v !== undefined && <span style={{whiteSpace: 'nowrap', color: toneColor(l.tone)}}>{l.v}</span>}
            </div>
          );
        })}
      </div>
      {v.note && <div style={{marginTop: 30 * s}}><Note s={s} delay={Math.round(4 + n * per)} color={dark ? C.marker : C.minus}>{v.note}</Note></div>}
    </div>
  );
};

export const ListCard: React.FC<VProps> = ({v, s, series, dur}) => {
  const frame = useCurrentFrame();
  const n = v.items.length;
  const per = Math.max(10, Math.min(30, (dur * 0.75) / n));
  const dark = series === 'mythos' || series === 'wasserfall';
  return (
    <div style={{display: 'flex', flexDirection: 'column', justifyContent: 'center', height: '100%', gap: 26 * s, color: dark ? C.white : C.ink}}>
      {v.title && <div style={{fontFamily: F.head, fontWeight: 850, fontSize: 64 * s, lineHeight: 1.1, marginBottom: 14 * s}}>{v.title}</div>}
      {v.items.map((it: string, i: number) => {
        const t = ease(frame, 4 + i * per, 14 + i * per);
        return (
          <div key={i} style={{display: 'flex', gap: 24 * s, alignItems: 'baseline', opacity: t, transform: `translateY(${(1 - t) * 20}px)`}}>
            <span style={{fontFamily: F.head, fontWeight: 900, fontSize: 52 * s, background: C.marker, color: C.ink, minWidth: 70 * s, textAlign: 'center'}}>{i + 1}</span>
            <span style={{fontFamily: F.head, fontWeight: 600, fontSize: (v.size ?? 50) * s, lineHeight: 1.2}}>{it}</span>
          </div>
        );
      })}
    </div>
  );
};

export const Sources: React.FC<VProps> = ({v, s, series}) => {
  const dark = series === 'mythos' || series === 'wasserfall';
  const a = useAppear(0);
  return (
    <div style={{display: 'flex', flexDirection: 'column', justifyContent: 'center', height: '100%', gap: 18 * s, color: dark ? C.white : C.ink, opacity: a}}>
      <div style={{fontFamily: F.head, fontWeight: 850, fontSize: 56 * s}}>{v.title ?? 'Quellen & Annahmen'}</div>
      {v.lines.map((l: string, i: number) => (
        <div key={i} style={{fontFamily: F.mono, fontWeight: 500, fontSize: (v.size ?? 32) * s, lineHeight: 1.35}}>– {l}</div>
      ))}
      <div style={{marginTop: 20 * s, fontFamily: F.head, fontWeight: 700, fontSize: 36 * s, background: C.marker, color: C.ink, padding: `${8 * s}px ${16 * s}px`, alignSelf: 'flex-start'}}>Modellrechnung · keine Anlageberatung</div>
    </div>
  );
};

export const Chapter: React.FC<VProps> = ({v, s, series}) => {
  const a = useAppear(0);
  const dark = series === 'mythos' || series === 'wasserfall';
  return (
    <div style={{display: 'flex', flexDirection: 'column', justifyContent: 'center', height: '100%', gap: 20 * s}}>
      <div style={{fontFamily: F.mono, fontWeight: 700, fontSize: 44 * s, color: dark ? C.marker : C.minus, opacity: a}}>KAPITEL {v.no}</div>
      <div style={{fontFamily: F.head, fontWeight: 900, fontStretch: '110%', fontSize: 110 * s, lineHeight: 1.02, color: dark ? C.white : C.ink, transform: `translateY(${(1 - a) * 40}px)`, opacity: a}}>{v.title}</div>
    </div>
  );
};

export const Cta: React.FC<VProps> = ({v, s, series}) => {
  const a = useAppear(0);
  const b = useAppear(16);
  const dark = series === 'mythos' || series === 'wasserfall';
  return (
    <div style={{display: 'flex', flexDirection: 'column', justifyContent: 'center', height: '100%', gap: 40 * s}}>
      <div style={{fontFamily: F.head, fontWeight: 850, fontSize: (v.size ?? 80) * s, lineHeight: 1.08, color: dark ? C.white : C.ink, opacity: a, transform: `translateY(${(1 - a) * 30}px)`}}>{v.question}</div>
      {v.sub && <div style={{opacity: b}}><Kicker s={s}>{v.sub}</Kicker></div>}
    </div>
  );
};
