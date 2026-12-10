% =========================================================================
% Stirling Engine Thermodynamic Cycle & Power Output Analysis
% Author: RAH333 | B.Tech Mechanical Engineering Project
% =========================================================================
clc; clear; close all;

% 1. Operating & Geometric Parameters
T_H = 600;              % Heater head hot-end temperature (K)
T_C = 310;              % Finned cooler cold-end temperature (K)
R = 287;                % Specific gas constant for dry air (J/kg-K)
m = 0.00055;            % Total trapped working gas mass (kg)
V_min = 0.00014;        % Minimum cycle volume (m^3)
V_max = 0.00032;        % Maximum cycle volume (m^3)
mech_eff = 0.78;        % Assumed mechanical efficiency (friction & seal loss)

% 2. Ideal Thermal Efficiency & Net Cyclic Work
eta_ideal = (1 - (T_C / T_H)) * 100;
W_net = m * R * (T_H - T_C) * log(V_max / V_min);

% 3. Speed Sweep (200 RPM to 800 RPM)
N_rpm = 200:100:800;
freq_hz = N_rpm / 60;
P_indicated = W_net .* freq_hz;             % Indicated Power (Watts)
P_brake = P_indicated .* mech_eff;          % Shaft Brake Power (Watts)
Torque_Nm = P_brake ./ (2 * pi * freq_hz);  % Output Shaft Torque (N-m)

% 4. Display Summary Results
fprintf('=== STIRLING ENGINE PERFORMANCE SUMMARY ===\n');
fprintf('Hot Source Temp (T_H)   : %.1f K\n', T_H);
fprintf('Cold Sink Temp (T_C)    : %.1f K\n', T_C);
fprintf('Ideal Thermal Efficiency: %.2f %%\n', eta_ideal);
fprintf('Net Work per Cycle      : %.3f J\n\n', W_net);

fprintf('Speed (RPM) | Indicated Power (W) | Brake Power (W) | Torque (N-m)\n');
fprintf('-------------------------------------------------------------------\n');
for i = 1:length(N_rpm)
    fprintf('%11d | %19.2f | %15.2f | %12.4f\n', ...
        N_rpm(i), P_indicated(i), P_brake(i), Torque_Nm(i));
end
