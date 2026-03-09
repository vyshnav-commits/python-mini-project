import pandas as pd
import matplotlib.pyplot as plt #graph ne upayogikunna libra

#oru cheriya data set nirmikunnu
data = {
    'course': ['python','data science','AI'],
    'status': ['55','67','96']
}
#ithine oru data frame ayi marunnu
df = pd.DataFrame(data)

#graph nirmikkunnu
plt.bar(df['course'],df['status'], color='skyblue')

#graph nu name label kodukkunu
plt.title('My learning prograss')
plt.xlabel('Courses')
plt.ylabel('Progress Percentage')

plt.ylim(0,100)#y axis 0 muthal 100 vare

#grid line cherkkunu
plt.grid(axis='y',linestyle='--',alpha=0.7)

print("--- My progress ---")
print(df)
plt.show()
