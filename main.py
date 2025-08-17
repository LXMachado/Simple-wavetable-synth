import numpy as np
import scipy.io.wavfile as wav

def main():
    sample_rate = 44100
    f = 440  # frequency in Hz
    t = 3    # duration in seconds
    wave = np.sin
    wavetable_length = 64
    
    # Create wavetable
    wave_table = np.zeros(wavetable_length)
    for n in range(wavetable_length):
        wave_table[n] = wave(2 * np.pi * n / wavetable_length)
    
    # Create output buffer
    output = np.zeros(sample_rate * t)
    
    # Calculate index increment
    index_increment = f * wavetable_length / sample_rate
    
    # Fill output buffer using wavetable lookup
    index = 0
    for n in range(len(output)):
        output[n] = wave_table[int(np.floor(index))]
        index += index_increment
        index %= wavetable_length
    
    # Write to WAV file
    wav.write('sine440.wav', sample_rate, output.astype(np.float32))

if __name__ == "__main__":
    main()
  