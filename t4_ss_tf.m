R = 100; 
L = 0.1; 
Cap = 1e-6;


A = [0 1/Cap; -1/L -R/L];
B = [0; 1/L];
C = [1 0; 0 1];
D = [0; 0];

sys = ss(A, B, C, D);

figure;
subplot(2,2,1); 
step(sys(1)); 
title('Escalón Vc (SS)');
subplot(2,2,2); 
step(sys(2)); 
title('Escalón iL (SS)');
subplot(2,2,3); 
impulse(sys(1)); 
title('Impulso Vc (SS)');
subplot(2,2,4); 
impulse(sys(2)); 
title('Impulso iL (SS)');




% Funcion de transferencia a partir de espacio de estado
[num, den] = ss2tf(A,B,C,D);

tfvc = tf(num(1,:), den);
tfic = tf(num(2,:), den);

figure;
subplot(2,2,1); 
step(tfvc); 
title('Escalón Vc (TF)');
subplot(2,2,2); 
step(tfic); 
title('Escalón iL (TF)');
subplot(2,2,3); 
impulse(tfvc); 
title('Impulso Vc (TF)');
subplot(2,2,4); 
impulse(tfic); 
title('Impulso iL (TF)');