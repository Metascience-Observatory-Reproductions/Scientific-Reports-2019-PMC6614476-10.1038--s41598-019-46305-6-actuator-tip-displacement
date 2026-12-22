% Regenerate Supplementary Tables S1-S4 of Inamuddin & Kashmery 2019 (Sci Rep 9:9877) in MATLAB
% or GNU Octave and compare every cell with supplementary_tables_s1_s4.csv.
% MATLAB: rng('default') is the Mersenne Twister seeded with 5489. Octave reaches the same
% stream only after loading the state in mt19937_seed5489_state.txt.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end

fmt = ['%s %s %s' repmat(' %f', 1, 11)];
fid = fopen('tables_3_4.csv');
b = textscan(fid, fmt, 'Delimiter', ',', 'HeaderLines', 1);
fclose(fid);
base = [b{4:14}];
T3 = base(1:10, :);                 % Table 3, PVDF/SGO/PPy/Pt (trial 1)
T4 = base(11:20, :);                % Table 4, PVDF/SGO/Pt (trial 1)

fid = fopen('supplementary_tables_s1_s4.csv');
p = textscan(fid, fmt, 'Delimiter', ',', 'HeaderLines', 1);
fclose(fid);
pub = [p{4:14}];

gen = zeros(40, 11);
for run = 1:21
  c_low = 0;  while c_low < 0.7,  c_low = 0.8 * rand;  end
  c_mid = 0;  while c_mid < 4.0,  c_mid = 4.1 * rand;  end
  c_high = 0; while c_high < 0.1, c_high = 0.2 * rand; end
  C = [c_low c_low c_mid c_mid c_mid c_mid c_mid c_mid c_mid c_high c_high];
  U = rand(10, 11);                 % filled column by column
  if run == 14, gen(1:10, :)  = T4 + U .* C; end   % Table S1
  if run == 15, gen(11:20, :) = T4 + U .* C; end   % Table S2
  if run == 20, gen(21:30, :) = T3 + U .* C; end   % Table S3
  if run == 21, gen(31:40, :) = T3 + U .* C; end   % Table S4
end

printed = round(gen * 1e4) / 1e4;
ok = abs(printed - pub) < 1e-9 & abs(pub - gen) <= 5e-5 + 1e-12;
for t = 1:4
  fprintf('Table S%d: %d of 110 cells reproduced\n', t, nnz(ok(10*t-9:10*t, :)));
end
fprintf('largest |published - generated|: %.4e\n', max(abs(pub(:) - gen(:))));
fprintf('%d of %d published cells reproduced in MATLAB/Octave.\n', nnz(ok), numel(ok));
if nnz(ok) ~= numel(ok)
  exit(1);
end
