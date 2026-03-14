import numpy as np

# 2026

# Monte Carlo for the volume of a ball to determine pi
def pi_montecarlo(samples: int):
    '''
    Uses Monte Carlo to approximate pi by counting what fraction of randomly selected coordinates in the box [-1,1]x[-1,1] lie inside a circle of radius 1. More specifically, it approximates pi/4.

    Args
    ----
    samples : An integer representing the number of random samples to draw from.

    Returns
    -------
    coords : A (samples, 2) array of coordinates chosen. Can be used for plotting.
    p : the fraction of points chosen that lie inside a circle of radius 1. Should converge to $pi/4$ in the large sample limit.
    z : A (samples,) array of the modulus (distance from origin) for each point.
    '''

    x = np.random.uniform(-1,1,(samples, 1))
    y = np.random.uniform(-1,1,(samples, 1))
    z = np.sqrt(x**2 + y**2)
    p = np.count_nonzero(np.where(z <= 1, 1, 0)) / len(z)
    coords = np.concatenate((x,y),1)
    return coords, p, z.flatten()

if __name__ == '__main__':
    _, pie = pi_montecarlo(2000)
    print(pie - np.pi / 4)