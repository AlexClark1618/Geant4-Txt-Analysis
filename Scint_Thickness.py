import numpy as np
import matplotlib.pyplot as plt
from Geant4_Data_Analysis import analyze_data, write_csv
from Edep_Ratio_Calculator import vis_prep

output_file = "geant4_sim_Pb25_analyzed_data.csv"

Pb25_data_list = [
      ['25Pb_05S.txt','25Pb_05S.txt','25Pb_05S.txt'],
      ['25Pb_07S.txt','25Pb_07S.txt','25Pb_07S.txt'],
      ['25Pb_08S.txt','25Pb_08S.txt','25Pb_08S.txt'],
      ['25Pb_09S.txt','25Pb_09S.txt','25Pb_09S.txt'],
      ['25Pb_1S.txt','25Pb_1S.txt','25Pb_1S.txt'],
      ['25Pb_1_5S.txt','25Pb_1_5S.txt','25Pb_1_5S.txt'],
      ['25Pb_2S.txt','25Pb_2S.txt','25Pb_2S.txt'],
      ['25Pb_3S.txt','25Pb_3S.txt','25Pb_3S.txt'],
      ['25Pb_4S.txt','25Pb_4S.txt','25Pb_4S.txt'],
      ['25Pb_5S.txt','25Pb_5S.txt','25Pb_5S.txt'],
      ['25Pb_75S.txt','25Pb_75S.txt','25Pb_75S.txt'],
      ['25Pb_10S.txt','25Pb_10S.txt','25Pb_10S.txt'],
      ['25Pb_RLS.txt','25Pb_RLS.txt','25Pb_RLS.txt']

]

scint_thickness = np.array([0.5, 0.7, 0.8, 0.9, 1, 1.5, 2, 3, 4, 5, 7.5, 10, 41.31])
    
scint_data = vis_prep('geant4_sim_Pb25_analyzed_data.csv', scint_thickness)

plt.plot(scint_thickness, scint_data[0][1], marker = 'o', linestyle = '-' , label = 'Mean Edep > 0 (Water)')
plt.errorbar(scint_thickness, scint_data[1][1], marker = 'o', linestyle = '-', label = 'Mean Edep >= 1.7 MeV (Water)')

plt.xlabel("Scintillator Thickness (cm)")
plt.ylabel("Mean Energy Deposition Ratio")
plt.ylim(0,1)
plt.title("Mean Ratios vs Material Thickness")
plt.legend(loc = 'upper right')
plt.grid()
plt.show()