% Regenerate the Wilcoxon rank-sum p-values of Tables 12 and 13 of PMC12475243 (Blankson et al.,
% Scientific Reports 15, 33078, 2025) from MATLAB's rng(42) stream. Runs in MATLAB and in GNU
% Octave (Octave loads MATLAB's MT19937 state for seed 42 from mt19937_seed42_state.txt).
% See replay.py for the same recipe in NumPy and for compare.csv.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed42_state.txt'));
else
  rng(42);
end
rand(524, 1);                 % draws 0-523: not tied to any printed value
T12 = rand(23, 8);            % Table 12: 23 functions x 8 comparisons, filled column by column
T13 = rand(12, 8);            % Table 13: 12 functions x 8 comparisons
% column of the rand block and exponent k for each printed comparison (p = 1.6754*10^k*rand)
names = {'SCA vs EOBAVO', 'PSO vs EOBAVO', 'WOA vs EOBAVO', 'SSA vs EOBAVO', ...
         'AVO vs EOBAVO', 'OBAVO vs EOBAVO', 'ROBAVO vs EOBAVO'};
lay12 = [1 -8; 2 -8; 4 -5; 5 -5; 6 -5; 7 -5; 8 -5];   % Table 12 column 3 is not printed
lay13 = [1 -5; 2 -5; 3 -5; 5 -5; 6 -5; 8 -4; 4 -5];   % Table 13 column 7 is not printed
P12 = zeros(23, 7); P13 = zeros(12, 7);
for c = 1:7
  P12(:, c) = 1.6754 * 10^lay12(c, 2) * T12(:, lay12(c, 1));
  P13(:, c) = 1.6754 * 10^lay13(c, 2) * T13(:, lay13(c, 1));
end
expected_miss = {'table12', 'F22', 'SCA vs EOBAVO'; 'table13', 'CEC10', 'OBAVO vs EOBAVO'};

full = 0; digits = 0; na = 0; miss = 0; unexpected = 0; nclaimed = 0;
files = {'table12', 'table13'}; P = {P12, P13};
for t = 1:2
  txt = fileread([files{t} '.csv']);
  if exist('OCTAVE_VERSION', 'builtin')
    txt = strrep(txt, char([226 136 146]), '-');  % U+2212 minus, UTF-8 bytes (Octave)
  else
    txt = strrep(txt, char(8722), '-');           % U+2212 minus (MATLAB)
  end
  lines = regexp(strtrim(txt), '\r?\n', 'split');
  for i = 2:numel(lines)
    f = strsplit(lines{i}, ',');
    for c = 1:7
      cell_ = f{2 * c};
      tok = regexp(cell_, '^(\d+)\.(\d+)E\s*([+-]?\d+)$', 'tokens', 'once');
      if isempty(tok)
        na = na + 1;
        continue
      end
      d = numel(tok{2});
      gs = sprintf('%.*E', d, P{t}(i - 1, c));
      gt = regexp(gs, '^(\d+\.\d+)E([+-]?\d+)$', 'tokens', 'once');
      same_mant = strcmp(gt{1}, [tok{1} '.' tok{2}]);
      same_exp = str2double(gt{2}) == str2double(tok{3});
      is_exp = any(strcmp(expected_miss(:, 1), files{t}) & strcmp(expected_miss(:, 2), f{1}) & ...
                   strcmp(expected_miss(:, 3), names{c}));
      if ~is_exp, nclaimed = nclaimed + 1; end
      if same_mant && same_exp
        full = full + 1;
      elseif same_mant
        digits = digits + 1;
      else
        miss = miss + 1;
        if ~is_exp
          unexpected = unexpected + 1;
          fprintf('UNEXPECTED: %s %s %s printed %s generated %s\n', files{t}, f{1}, names{c}, cell_, gs);
        end
      end
      if is_exp && (same_mant)
        unexpected = unexpected + 1;
      end
    end
  end
end
fprintf('in full: %d; digits only: %d; NA: %d; not reproduced (expected 2): %d\n', full, digits, na, miss);
fprintf('\n%d of %d claimed p-value cells reproduced in MATLAB/Octave.\n', nclaimed - unexpected, nclaimed);
if unexpected > 0 && ~exist('OCTAVE_VERSION', 'builtin'), error('mismatch'); end
if unexpected > 0, exit(1); end
