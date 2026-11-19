#include<iostream>
using namespace std;

int main() {
    int n;
    int p[20], bt[20], wt[20], tat[20];
    float avgtat = 0;
    float avgwt = 0;

    cout << "enter no. of processes: ";
    cin >> n;

    for(int i = 0; i < n; i++) {
        p[i] = i + 1; 
        cout << "enter burst time for process " << i + 1 << ": ";
        cin >> bt[i];
    }

    for(int i = 0; i < n; i++) {
        for(int j = i + 1; j < n; j++) {
            if(bt[i] > bt[j]) {
                // Swap burst times
                int temp = bt[i];
                bt[i] = bt[j];
                bt[j] = temp;

                temp = p[i];
                p[i] = p[j];
                p[j] = temp;
            }
        }
    }

    wt[0] = 0; 
    for(int i = 1; i < n; i++) {
        wt[i] = wt[i-1] + bt[i-1];
    }

    for(int i = 0; i < n; i++) {
        tat[i] = wt[i] + bt[i];
        avgtat += tat[i];
        avgwt += wt[i];
    }

    cout << "process\tburst time\twaiting time\ttat\n";
    for(int i = 0; i < n; i++) {
        cout << p[i] << "\t" << bt[i] << "\t\t" << wt[i] << "\t\t" << tat[i] << "\n";
    }

    cout << "Average waiting time: " << avgwt / n << "\n";
    cout << "Average turnaround time: " << avgtat / n << "\n";

    return 0;
}