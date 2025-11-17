import cmath
import matplotlib.pyplot as plt
import time

# Sampled signal data
signal = [
    0.00000000e+00, 5.57590997e+00, 2.04087031e+00, -8.37717508e+00, -5.02028540e-01,
    1.00000000e+01, -5.20431056e+00, -7.68722952e-01, -5.56758182e+00, 1.02781920e+01,
    1.71450552e-15, -1.02781920e+01, 5.56758182e+00, 7.68722952e-01, 5.20431056e+00,
    -1.00000000e+01, 5.02028540e-01, 8.37717508e+00, -2.04087031e+00, -5.57590997e+00
]

# Time samples (0 to 0.95 seconds, sampled every 0.05s)
time_samples = [i * 0.05 for i in range(len(signal))]

# Plot the sampled time-domain signal
plt.figure(figsize=(12, 6))
plt.plot(time_samples, signal, marker='o')
plt.title("Sampled Signal")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.show()


# Manual FFT Implementation
def fft(x):
    N = len(x)
    if N <= 1:
        return x
    even = fft(x[0::2])
    odd = fft(x[1::2])
    result = [0] * N
    for k in range(N // 2):
        twiddle = cmath.exp(-2j * cmath.pi * k / N) * odd[k]
        result[k] = even[k] + twiddle
        result[k + N // 2] = even[k] - twiddle
    return result

# Measure FFT execution time
start_time = time.time()
fft_result = fft(signal)
end_time = time.time()
execution_time = end_time - start_time

# Compute magnitude spectrum
fft_magnitude = [abs(x) for x in fft_result]
N = len(signal)
fs = 20  # Sampling rate in Hz
frequencies = [k * fs / N for k in range(N // 2)]

# Plot the FFT magnitude spectrum
plt.figure(figsize=(12, 6))
plt.stem(frequencies, fft_magnitude[:N // 2])  # fixed line
plt.title("FFT Magnitude Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("Magnitude")
plt.grid(True)
plt.show()

# Identify dominant frequencies
threshold = 0.9 * max(fft_magnitude)
print("Significant Frequencies Detected:")
for i, mag in enumerate(fft_magnitude[:N // 2]):
    if mag >= threshold:
        freq = i * fs / N
        print(f" Peak at {freq:.2f} Hz with magnitude {mag:.2f}")

# Display FFT execution time
print(f"\n FFT Execution Time: {execution_time:.6f} seconds")
