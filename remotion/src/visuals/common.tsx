import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig, Easing} from 'remotion';
import {C, F, fmt} from '../theme';

export type VProps = {v: any; dur: number; format: 'short' | 'long'; series: string; box: {W: number; H: number}; s: number};

export const useAppear = (delay = 0, damping = 18) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  return spring({frame: frame - delay, fps, config: {damping, mass: 0.7}});
};

export const ease = (frame: number, a: number, b: number) =>
  interpolate(frame, [a, b], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.bezier(0.2, 0.7, 0.2, 1)});

export const Count: React.FC<{value: number; from?: number; start: number; end: number; decimals?: number; prefix?: string; suffix?: string}> = ({value, from = 0, start, end, decimals = 0, prefix = '', suffix = ''}) => {
  const frame = useCurrentFrame();
  const t = ease(frame, start, end);
  const cur = from + (value - from) * t;
  return <span style={{fontVariantNumeric: 'tabular-nums'}}>{prefix}{fmt(cur, decimals)}{suffix}</span>;
};

export const toneColor = (tone?: string, fallback = C.ink) =>
  tone === 'plus' ? C.plus : tone === 'minus' ? C.minus : tone === 'muted' ? C.muted : fallback;

export const Kicker: React.FC<{children: React.ReactNode; s: number; color?: string; bg?: string}> = ({children, s, color = C.ink, bg = C.marker}) => (
  <div style={{display: 'inline-block', fontFamily: F.head, fontWeight: 800, fontStretch: '112%', fontSize: 40 * s, letterSpacing: 0.5,
    color, background: bg, padding: `${6 * s}px ${16 * s}px`, transform: 'rotate(-1.5deg)'}}>{children}</div>
);

export const Note: React.FC<{children: React.ReactNode; s: number; color?: string; delay?: number}> = ({children, s, color = C.minus, delay = 0}) => {
  const a = useAppear(delay);
  return <div style={{fontFamily: F.hand, fontWeight: 700, fontSize: 64 * s, color, opacity: a, transform: `rotate(-3deg) translateY(${(1 - a) * 20}px)`, lineHeight: 1.05}}>{children}</div>;
};
