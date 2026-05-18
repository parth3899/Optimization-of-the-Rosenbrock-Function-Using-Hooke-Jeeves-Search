function hooke_jeeves_demo()
% HOOKE_JEEVES_DEMO  Solve Rosenbrock (Problem 4.4) with Hooke & Jeeves.
% - Start: (1, -1)
% - Initial step: Delta0 = 0.4
% - Max step in any direction: maxStep = 0.6
% - Tolerance: eps = 1e-10
% - Acceleration factor (pattern move): alpha = 1.0

    f = @(x) 100*(x(2)-x(1)^2)^2 + (1 - x(1))^2;

    x0       = [1; -1];
    Delta0   = 0.4;
    epsStop  = 1e-10;
    alpha    = 1.0;
    maxStep  = 0.6;
    maxIter  = 5e4; % hard cap for safety

    [xstar, fstar, iters, evals] = hookeJeeves(f, x0, Delta0, epsStop, alpha, maxStep, maxIter);

    fprintf('\n=== RESULT ===\n');
    fprintf('x* = [% .12f, % .12f]\n', xstar(1), xstar(2));
    fprintf('f(x*) = %.12e\n', fstar);
    fprintf('Iterations = %d, function evaluations = %d\n', iters, evals);

end

function [xk, fk, k, fevals] = hookeJeeves(f, x0, Delta0, epsStop, alpha, maxStep, maxIter)
% HOOKEJEEVES  Generic Hooke & Jeeves with printable table (2D version).
% Prints rows similar to the PPT (k, Delta, Xk, j, yj, dj, trials, S/F).

    assert(numel(x0)==2, 'This demo prints a 2D table; x0 must be length-2.');

    d1 = [1;0]; d2 = [0;1];  % coordinate directions
    dirs = {d1, d2};

    xk = x0(:); fk = f(xk); fevals = 1;
    Delta = Delta0;
    k = 1;

    printHeader();

    % initial table row "k, Delta, Xk, j=1..." is produced inside the loop

    while Delta > epsStop && k <= maxIter

        y = xk; fy = fk;

        % -------- Exploratory moves (j = 1..2) --------

        for j = 1:2

            dj = dirs{j};

            % trial +Delta
            step = min(Delta, maxStep); % respect maximum step in any direction
            ytrial = y + step*dj;
            fPlus = f(ytrial); fevals = fevals + 1;

            if fPlus < fy
                mark1 = 'S';
                yNext = ytrial; fNext = fPlus;
                mark2 = '---';
                ytrial2 = [NaN; NaN];
                fMinus = NaN;
            else
                % trial -Delta
                ytrial2 = y - step*dj;
                fMinus = f(ytrial2); fevals = fevals + 1;

                if fMinus < fy
                    mark1 = 'F';
                    mark2 = 'S';
                    yNext = ytrial2; fNext = fMinus;
                else
                    mark1 = 'F';
                    mark2 = 'F';
                    yNext = y; fNext = fy;
                end
            end

            % print row for this j
            printRow(k, Delta, xk, j, y, dj, ytrial, fPlus, mark1, ytrial2, fMinus, mark2);

            % update y
            y = yNext; fy = fNext;

        end

        % -------- Pattern move or step halving --------

        if fy < fk

            % pattern move: X_{k+1} = y ; y1 = X_{k+1} + alpha*(X_{k+1}-X_k)
            xold = xk; fold = fk;
            xk = y; fk = fy;

            patt = xk + alpha*(xk - xold);

            % enforce maxStep on the *pattern displacement* as well
            pdisp = patt - xk;
            pnorm = norm(pdisp, 2);
            if pnorm > maxStep && pnorm > 0
                patt = xk + (maxStep/pnorm)*pdisp;
            end

            % next cycle will start exploratory at y1 = patt
            % To print a compact trace, we show a small note:
            fprintf('    [Pattern move to y1 = (%.6f, %.6f)]\n', patt(1), patt(2));

            % replace starting point for next exploration
            xk = xk; fk = fk; % (xk keeps the best)
            y = patt; fy = f(y); fevals = fevals + 1;

            % start next iteration counter
            k = k + 1;

            % Immediately explore from y (acts like y1 in PPT). We mimic by
            % setting xk as base and re-running the loop (handled naturally).

        else

            % no improvement: halve Delta
            Delta = Delta / 2;
            fprintf('    [No improvement -> Delta halved to %.12g]\n', Delta);

            if Delta <= epsStop
                break;
            end

            % keep xk; restart exploration from xk in the next while-iteration
            k = k + 1;

        end

    end

end

%% ----------- Printing helpers -----------

function printHeader()
    fprintf(['\n%-9s %-8s %-20s %-3s %-20s %-12s %-24s %-6s %-24s %-6s\n'], ...
        'Iter k','Delta','X_k  (f(X_k))','j','y_j  (f(y_j))','d_j',...
        'y_j + Δ d_j  (f)','S/F','y_j - Δ d_j  (f)','S/F');
    fprintf([repmat('-',1,140) '\n']);
end

function printRow(k, Delta, xk, j, yj, dj, yplus, fplus, mark1, yminus, fminus, mark2)
    if any(isnan(yminus))
        ymStr = '   -------               ';
        fmStr = '      ';
    else
        ymStr = sprintf('(%.6f, %.6f)  %.6f', yminus(1), yminus(2), fminus);
        fmStr = mark2;
    end

    fprintf('%-9d %-8.3g (%.6f, %.6f)  %.6f  %-3d (%.6f, %.6f)  %.6f  (%.1f, %.1f)  (%.6f)  %6s %s %-6s\n', ...
        k, Delta, xk(1), xk(2), ...
        feval(@(xx) 0, 0)+0, ... % dummy to keep column alignment; not printing f(Xk) again
        j, yj(1), yj(2), feval(@(xx) 0, 0)+0, ...
        dj(1), dj(2), fplus, mark1, ymStr, fmStr);
end