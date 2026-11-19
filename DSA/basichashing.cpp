#include<bits/stdc++.h>
using namespace std;
int count(int number,int arr[],int size){
    int cnt=0;
    for(int i=0;i<size;i++){
        if(arr[i]==number) cnt+=1;
    }
    return cnt;
}
//Time Complexity=O(n) for each element
//Hashing Is prestoring and fetching whenever required
//Creation of hash array of size equal to max of the given array
int main(){
    int n ;
    cin>>n;
    int arr[n];
    for (int i=0;i<n;i++){
        cin>>arr[i];
    }
    //precomputation
    int hash[13]={0};
    for(int i=0;i<n;i++){
        hash[arr[i]]+=1;
    }
    // Fetching
    int q;
    cin>>q;
    while(q--){
        int number;
        cin>>number;
        cout<<hash[number]<<endl;
    }
    return 0;
}


