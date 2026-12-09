export type Format = 'short' | 'long';
export type Series = 'wachstum' | 'wasserfall' | 'kaufkraft' | 'mythos' | 'basics';
export type Caption = {text: string; from: number; to: number};
export type Visual = {type: string; [k: string]: any};
export type Scene = {
  id: string;
  startFrame: number;
  durationInFrames: number;
  audio?: string | null;
  visual: Visual;
  captions: Caption[];
  series?: Series;
};
export type EpisodeProps = {
  format: Format;
  series: Series;
  episodeId: string;
  title: string;
  fps: number;
  durationInFrames: number;
  scenes: Scene[];
  showCaptions?: boolean;
  chunk?: {from: number; to: number} | null;
};
