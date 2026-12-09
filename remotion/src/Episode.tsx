import React from 'react';
import {AbsoluteFill, Sequence, useCurrentFrame, useVideoConfig, Audio, staticFile, interpolate} from 'remotion';
import {EpisodeProps, Scene} from './types';
import {C, F, BRAND, layout, seriesBg} from './theme';
import {TitleCard, BigNum, Compare, Myth, Steps, ListCard, Sources, Chapter, Cta} from './visuals/Cards';
import {LineChart, Waterfall, Bars} from './visuals/Charts';

const MAP: Record<string, React.FC<any>> = {
  title: TitleCard, bignum: BigNum, compare: Compare, myth: Myth, steps: Steps, list: ListCard,
  sources: Sources, chapter: Chapter, cta: Cta, line: LineChart, waterfall: Waterfall, bars: Bars,
};

const Background: React.FC<{series: string}> = ({series}) => {
  const b = seriesBg(series as any);
  if (series === 'wachstum' || series === 'basics') {
    return <AbsoluteFill style={{background: b.bg, backgroundImage: `linear-gradient(${C.grid} 2px, transparent 2px), linear-gradient(90deg, ${C.grid} 2px, transparent 2px)`, backgroundSize: '54px 54px', backgroundPosition: '-1px -1px'}} />;
  }
  if (series === 'kaufkraft') {
    return <AbsoluteFill style={{background: b.bg}}><AbsoluteFill style={{background: 'repeating-linear-gradient(-45deg, rgba(0,0,0,0.035) 0 22px, transparent 22px 44px)'}} /></AbsoluteFill>;
  }
  if (series === 'wasserfall') {
    return <AbsoluteFill style={{background: `radial-gradient(circle at 50% 35%, #2A2A2A 0%, ${C.night} 70%)`}} />;
  }
  return <AbsoluteFill style={{background: C.night}}><AbsoluteFill style={{background: 'radial-gradient(circle at 80% 10%, rgba(215,38,30,0.18), transparent 50%)'}} /></AbsoluteFill>;
};

const Captions: React.FC<{scene: Scene; format: 'short' | 'long'}> = ({scene, format}) => {
  const frame = useCurrentFrame();
  const cap = scene.captions.find((c) => frame >= c.from && frame < c.to);
  if (!cap) return null;
  const L = layout(format);
  const short = format === 'short';
  const pop = interpolate(frame - cap.from, [0, 4], [0.92, 1], {extrapolateRight: 'clamp'});
  return (
    <div style={{position: 'absolute', left: L.left, right: L.right, bottom: short ? L.bottom + 20 : 36, height: short ? 230 : 120, display: 'flex', alignItems: 'flex-end', justifyContent: 'center'}}>
      <div style={{textAlign: 'center', transform: `scale(${pop})`, lineHeight: 1.32}}>
        <span style={{fontFamily: F.head, fontWeight: 800, fontSize: short ? 56 : 46, color: C.ink, background: C.marker, padding: '2px 14px', boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone' as any, boxShadow: '0 6px 0 rgba(0,0,0,0.18)'}}>{cap.text}</span>
      </div>
    </div>
  );
};

const Progress: React.FC<{total: number; format: 'short' | 'long'; dark: boolean}> = ({total, format, dark}) => {
  const frame = useCurrentFrame();
  const L = layout(format);
  const p = Math.min(1, frame / Math.max(1, total - 1));
  const y = format === 'short' ? L.top - 14 : L.H - 10;
  return (
    <div style={{position: 'absolute', left: 0, top: y, width: L.W, height: 10, background: dark ? 'rgba(255,255,255,0.15)' : 'rgba(0,0,0,0.1)'}}>
      <div style={{width: `${p * 100}%`, height: '100%', background: dark ? C.marker : C.ink}} />
    </div>
  );
};

export const Episode: React.FC<EpisodeProps> = (props) => {
  const {scenes, durationInFrames, series} = props;
  const {width, height} = useVideoConfig();
  const format: 'short' | 'long' = height > width ? 'short' : 'long';
  const L = layout(format);
  const short = format === 'short';
  const capH = short ? 250 : 130;
  const brandH = short ? 64 : 60;
  const box = {W: L.W - L.left - L.right, H: L.H - L.top - L.bottom - capH - brandH - 20};
  return (
    <AbsoluteFill>
      {scenes.map((sc) => {
        const ser = (sc.series ?? series) as string;
        const dark = ser === 'mythos' || ser === 'wasserfall';
        const Comp = MAP[sc.visual.type] ?? TitleCard;
        return (
          <Sequence key={sc.id} from={sc.startFrame} durationInFrames={sc.durationInFrames} name={sc.id}>
            <Background series={ser} />
            <div style={{position: 'absolute', left: L.left, top: L.top + 8, right: L.right, height: brandH, display: 'flex', alignItems: 'center', gap: 16}}>
              <span style={{fontFamily: F.head, fontWeight: 900, fontStretch: '118%', fontSize: short ? 30 : 26, letterSpacing: 1, color: dark ? C.white : C.ink, borderBottom: `5px solid ${C.minus}`}}>{BRAND.name}</span>
              {props.title && <span style={{fontFamily: F.mono, fontWeight: 500, fontSize: short ? 26 : 22, color: dark ? '#BDBDBD' : C.muted, whiteSpace: 'nowrap', overflow: 'hidden', textOverflow: 'ellipsis'}}>{props.title}</span>}
            </div>
            <div style={{position: 'absolute', left: L.left, top: L.top + brandH + 20, width: box.W, height: box.H}}>
              <Comp v={sc.visual} dur={sc.durationInFrames} format={format} series={ser} box={box} s={L.s} />
            </div>
            {props.showCaptions !== false && <Captions scene={sc} format={format} />}
            {sc.audio ? <Audio src={staticFile(sc.audio)} /> : null}
          </Sequence>
        );
      })}
      <ProgressLayer scenes={scenes} total={durationInFrames} format={format} series={series} />
    </AbsoluteFill>
  );
};

const ProgressLayer: React.FC<{scenes: Scene[]; total: number; format: 'short' | 'long'; series: string}> = ({scenes, total, format, series}) => {
  const frame = useCurrentFrame();
  const sc = scenes.find((x) => frame >= x.startFrame && frame < x.startFrame + x.durationInFrames) ?? scenes[scenes.length - 1];
  const ser = (sc?.series ?? series) as string;
  return <Progress total={total} format={format} dark={ser === 'mythos' || ser === 'wasserfall'} />;
};
