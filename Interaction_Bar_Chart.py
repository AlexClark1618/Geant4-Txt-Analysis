import matplotlib.pyplot as plt
import numpy as np

edepTotEnergy = 3286.68
edepCompton = 304.283
edepPP = 2688.11
edepIon = 281.078
edepPE = 13.1996
edepBrem = 0.00250592

interactions = ['Pair Production', 'Compton Scattering', 'Ionization', 'Photoelectric ', 'Bremsstrahlung']
values = [2688.11, 304.283, 281.078, 13.1996, 0.00250592]

bar_colors= ['blue', 'red', 'green', 'purple', 'orange']
legend = ['P.P. = 2688.110 MeV', 'C.S. = 304.283 MeV', 'Ion. = 281.078 MeV' , 'P.E. = 13.120 MeV', 'Brem. = 0.00251 MeV']
bars = plt.bar(interactions, values, color = bar_colors)

plt.legend(bars, legend, loc='right')
plt.axhline(y=edepTotEnergy, color='red', linestyle='--', linewidth=2, label = 'Total Energy Deposited')

plt.text(
    x=2,
    y = edepTotEnergy - 200,
    s = 'Total Energy Deposited = 3286.68 MeV',
    color = 'black',
    ha = 'center'
)

plt.title("Energy Deposited by Interaction Type (Pb = 0.25 in)")
plt.ylabel("Energy Deposited (MeV)")
plt.xticks(fontsize = 7)
plt.show()