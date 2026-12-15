#include <bits/stdc++.h>
using namespace std;
void leftRotatearraybykplaces(int k,vector<int>&nums){
    int n=nums.size();
    k=k%n;
    int temp[k];
    for(int i=0;i<k;i++){
        temp[i]=nums[i];
    }
    for(int i=k;i<n;i++){
        nums[i-k]=nums[i];
    }
    for(int i=0;i<k;i++){
        nums[n-k+i]=temp[i];
    }
}
void leftRotatearraybykplaces(int k,vector<int>&nums){
    int n=nums.size();
    k=k%n;
    reverse(nums.begin(),nums.begin()+k);
    reverse(nums.begin()+k,nums.end());
    reverse(nums.begin(),nums.end());
}
void reveerse(int arr[], int start, int end){
    while(start<end){
        int temp=arr[start];
        arr[start]=arr[end];
        arr[end]=temp;
        start++;
        end--;
    }
}

//brute force 
void moveZeroestoend(vector<int>& nums){
    int n=nums.size();
    vector<int>temp;
    for(int i=0;i<n;i++){
        if(nums[i]!=0){
            temp.push_back(nums[i]);
        }
    }
    int k=temp.size();
    for(int i=0;i<k;i++){
        nums[i]=temp[i];
    }
    for(int i=k;i<n;i++){
        nums[i]=0;
    }
}

// Optimised
void moveZeroiestoend(vector<int>&nums){
    int n=nums.size();
    int j=-1;
    //Finding the very first zero in the array
    for(int i=0;i<n;i++){
        if(nums[i]==0){
            j=i;
            break;
        }
    }
    if(j==-1) return;
    for(int i=j+1;i<n;i++){
        if(nums[i]!=0){
            swap(nums[i],nums[j]);
            j++;
        }
    }
}
int linearSearch(vector<int>&nums,int target){
    int n=nums.size();
    for(int i=0;i<n;i++){
        if(nums[i]==target) return i;
        
    }
    return -1;
}
void unionOftwosortedarrays(){
    
}
     