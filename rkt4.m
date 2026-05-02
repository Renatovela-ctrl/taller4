clc; clear; close all;


R = 100; 
L = 0.1; 
Cap = 1e-6;

A = [0 1/Cap; -1/L -R/L];
B = [0; 1/L];
C = [1 0; 0 1];
D = [0; 0];

ts = 0.015;          % tiempo total
dt = 1e-6;           % paso
t = 0:dt:ts;

u_step = 1;          % escalón
u_imp = zeros(size(t));
u_imp(1) = 1/dt;     % aproximación de impulso

% C.I
x0 = [0; 0];

%% RK4 -------------------------

%% =============================
% ESCALÓN
%% =============================
X_step = zeros(2, length(t));
X_step(:,1) = x0;

for k = 1:length(t)-1
    x = X_step(:,k);

    f = @(x,u) A*x + B*u;

    k1 = f(x, u_step);
    k2 = f(x + 0.5*dt*k1, u_step);
    k3 = f(x + 0.5*dt*k2, u_step);
    k4 = f(x + dt*k3, u_step);

    X_step(:,k+1) = x + (dt/6)*(k1 + 2*k2 + 2*k3 + k4);
end

Y_step = C * X_step + D * u_step;

%% =============================
% IMPULSO
%% =============================
X_imp = zeros(2, length(t));
X_imp(:,1) = x0;

for k = 1:length(t)-1
    x = X_imp(:,k);

    f = @(x,u) A*x + B*u;

    uk = u_imp(k);

    k1 = f(x, uk);
    k2 = f(x + 0.5*dt*k1, uk);
    k3 = f(x + 0.5*dt*k2, uk);
    k4 = f(x + dt*k3, uk);

    X_imp(:,k+1) = x + (dt/6)*(k1 + 2*k2 + 2*k3 + k4);
end

Y_imp = C * X_imp;


figure;
subplot(2,2,1);
plot(t, Y_step(1,:));
title('Escalón Vc (RK4)');

subplot(2,2,2);
plot(t, Y_step(2,:));
title('Escalón iL (RK4)');

subplot(2,2,3);
plot(t, Y_imp(1,:));
title('Impulso Vc (RK4)');

subplot(2,2,4);
plot(t, Y_imp(2,:));
title('Impulso iL (RK4)');