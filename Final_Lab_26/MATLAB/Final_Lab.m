% Import the myCobot
mycobot = importrobot("myCobot_Pro_600_2.urdf");

% Call Python script that takes an image of the maze, processes it into a
% matrix, solves the matrix, then saves the real world path.
pyrunfile("Lab5run.py")

% Reads in the real-world path
real_world_path = readmatrix('real_world_path.csv');
% Converts real-world path to meters.
real_world_path = real_world_path ./ 1000


% Run the simulation
out = sim("myCobot_Pro_600.slx", "ReturnWorkspaceOutputs", "on");
disp("Simulation Complete")

% Get the joint angle data and save it as .csv
data = [out.theta1, out.theta2, out.theta3, out.theta4, out.theta5, out.theta6];
data = squeeze(data);
data = data';
data = data .* (180/pi);
data(:, 2) = data(:, 2) - 90;
data(:, 4) = data(:, 4) - 90;
writematrix(data, "angles.csv")

% Run the robot movement
pyrunfile("send_tcp.py")