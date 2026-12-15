"""Independent reproduction of GenFocal v3 Eq 33 versus released aggregation.
Synthetic impulse signals, not paper data. NumPy required. No upstream pipeline run.
"""
import numpy as np
from scipy.interpolate import interp1d

def spectra(powers):
    # 8 hourly samples, impulses yield flat positive PSD across every rFFT bin.
    x = np.zeros((len(powers), 8)); x[:, 0] = np.sqrt(8*np.array(powers))
    return np.abs(np.fft.rfft(x, axis=-1))**2/8

def manuscript(pred, ref):
    return np.mean(np.abs(np.log(pred).mean(axis=0)-np.log(ref)))

def released_order(pred, ref):
    freq = np.fft.rfftfreq(8, d=1)
    pred_mean = pred.mean(axis=0)
    interpolated = interp1d(freq, pred_mean, kind='cubic', bounds_error=False, fill_value=np.nan)(freq)
    return np.nanmean(np.abs(np.log(ref)-np.log(interpolated)))

ref=spectra([3])[0]; a=spectra([1,9]); b=spectra([4,4])
ma,mb=manuscript(a,ref),manuscript(b,ref)
ca,cb=released_order(a,ref),released_order(b,ref)
assert np.isclose(ma,0) and np.isclose(mb,np.log(4/3))
assert np.isclose(ca,np.log(5/3)) and np.isclose(cb,np.log(4/3))
assert ma<mb and ca>cb
assert np.isclose(manuscript(b,ref),released_order(b,ref))
print(f'Eq33 A={ma:.6f}, B={mb:.6f}; released order A={ca:.6f}, B={cb:.6f}. Synthetic ranking reversal verified.')