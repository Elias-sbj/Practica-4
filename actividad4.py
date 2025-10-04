mport matplotlib.pyplot as plt

categories = ['Elias', 'Mauro', 'Rocha', 'Elche', 'David']
values = [19, 18, 16, 13, 12]

colors = ['blue', 'green', 'blue', 'green', 'orange']

plt.bar(categories, values, color=colors)

plt.xlabel('Categories')
plt.ylabel('Values')
plt.title('Colored Bar Graph')
plt.show()