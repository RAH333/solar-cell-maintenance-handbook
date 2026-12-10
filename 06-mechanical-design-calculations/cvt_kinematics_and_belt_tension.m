% =========================================================================
% Continuously Variable Transmission (CVT) Kinematics & Belt Tension Model
% Author: RAH333 | B.Tech Mechanical Engineering Project
% =========================================================================
clc; clear; close all;

% 1. Pulley & Belt Geometry
C = 0.250;                  % Fixed center-to-center shaft distance (m)
R1_min = 0.030;             % Minimum primary pitch radius - Underdrive (m)
R1_max = 0.085;             % Maximum primary pitch radius - Overdrive (m)
R2_max = 0.095;             % Maximum secondary pitch radius - Underdrive (m)
beta_deg = 28;              % Pulley sheave included groove angle (degrees)
mu = 0.35;                  % Coefficient of friction (rubber-aramid V-belt)
P_in = 1500;                % Input motor power (Watts)
N1_rpm = 1800;              % Input shaft speed (RPM)

% 2. Constant Belt Length Calculation from Low-Gear Geometry
L = 2*C + pi*(R1_min + R2_max) + ((R2_max - R1_min)^2)/C;

% 3. Sweep Primary Radius R1 & Solve for Secondary Radius R2
R1_vec = linspace(R1_min, R1_max, 7);
R2_vec = zeros(size(R1_vec));
speed_ratio = zeros(size(R1_vec));
T1_vec = zeros(size(R1_vec));
T2_vec = zeros(size(R1_vec));

omega1 = (2 * pi * N1_rpm) / 60;
beta_rad = deg2rad(beta_deg);

for k = 1:length(R1_vec)
    r1 = R1_vec(k);
    % Solve quadratic belt-length equation numerically for r2
    belt_eq = @(r2) 2*C + pi*(r1 + r2) + ((r2 - r1)^2)/C - L;
    r2 = fzero(belt_eq, 0.06);
    R2_vec(k) = r2;
    speed_ratio(k) = r2 / r1;

    % Wrap angle on primary pulley (radians) & linear belt speed (m/s)
    theta1 = pi - 2 * asin((r2 - r1) / C);
    v_belt = omega1 * r1;

    % Capstan friction ratio & belt tensions (neglecting centrifugal term)
    tension_ratio = exp((mu * theta1) / sin(beta_rad / 2));
    delta_T = P_in / v_belt;
    T2_vec(k) = delta_T / (tension_ratio - 1);
    T1_vec(k) = T2_vec(k) + delta_T;
end

% 4. Display Kinematic & Tension Table
fprintf('=== CVT KINEMATIC & BELT TENSION SUMMARY ===\n');
fprintf('Constant Belt Pitch Length (L): %.4f m\n\n', L);
fprintf('R1 (mm) | R2 (mm) | Ratio (i) | Tight Tension T1 (N) | Slack Tension T2 (N)\n');
fprintf('---------------------------------------------------------------------------\n');
for k = 1:length(R1_vec)
    fprintf('%7.1f | %7.1f | %9.2f | %20.2f | %20.2f\n', ...
        R1_vec(k)*1000, R2_vec(k)*1000, speed_ratio(k), T1_vec(k), T2_vec(k));
end
