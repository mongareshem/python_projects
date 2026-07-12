import matplotlib.pyplot as plt

squares = [1, 4, 9, 16, 25]
plt.plot(squares, linewidth=3)

# Set chart title and label axes
plt.title('Square Numbers',
          fontdict={'fontsize':24, 'family': 'serif', 'fontweight':'bold'})
plt.xlabel('Values', fontsize=14)
plt.ylabel('Square of Values', fontsize=14)

# Set the size of the ticks
plt.tick_params(axis='both', labelsize=14)

plt.show()