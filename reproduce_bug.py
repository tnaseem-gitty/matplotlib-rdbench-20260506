import matplotlib.pyplot as plt
import pickle

fig = plt.figure()
ax = fig.add_subplot(111)

time=[0,1,2,3,4]
speed=[40,43,45,47,48]

ax.plot(time,speed,label="speed")

leg=ax.legend()
leg.set_draggable(True) #pickling works after removing this line 

try:
    pickle.dumps(fig)
    print("Pickling successful")
except TypeError as e:
    print(f"Pickling failed: {str(e)}")

print("Script completed successfully, no errors.")
