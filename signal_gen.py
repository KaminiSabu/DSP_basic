import numpy as np
import matplotlib.pyplot as plt

Fs = 10000 # sampling rate in Hz
Duration = 1 # sec
Ts = 1/Fs
time_axis = np.arange(0,Duration,Ts)
noWaves = 3
freq_list = [150,200,300] # frequencies of individual signals
wave_arr = noWaves*[0] # array cntaining individual signals
plt.figure()
for i in range(noWaves):
    freq = freq_list[i]
    wave_arr[i] = np.sin(2*np.pi*freq*time_axis) # generate sine wave of certain frequency
    plt.subplot(3,1,i+1)
    plt.plot(time_axis[:100], wave_arr[i][:100])
    plt.title(str(freq)+' Hz')


sum_wave = wave_arr[0]+wave_arr[1]+wave_arr[2] # sample-by-sample addition of all signals
sum_wave = np.tile(sum_wave,3) # repeated over thrice duration
concat_wave = np.append(wave_arr[0],wave_arr[1]) # concatenation of the signals
concat_wave = np.append(concat_wave,wave_arr[2])
time_axis_dur = np.arange(0,3*Duration,Ts)
# for plotting 
sum_wave_plot = wave_arr[0][:300]+wave_arr[1][:300]+wave_arr[2][:300] # sample-by-sample addition of all signals
concat_wave_plot = np.append(wave_arr[0][:100],wave_arr[1][:100]) # concatenation of the signals
concat_wave_plot = np.append(concat_wave_plot,wave_arr[2][:100])
plt.figure()
plt.subplot(2,1,1)
plt.plot(time_axis[:300], sum_wave_plot)
plt.title('Sum')
plt.subplot(2,1,2)
plt.plot(time_axis[:300], concat_wave_plot)
plt.title('Concat')

