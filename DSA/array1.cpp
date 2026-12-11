#include <bits/stdc++.h>
using namespace std;
// decalring array globally initialises all of them with zero
int arr[10];
int largest(vector<int>&nums){
    int n =nums.size();
    sort(nums.begin(),nums.end());
    return nums[n-1];
}
int largest(vector<int>&nums){
    int n =nums.size();
    int max=nums[0];
    for(int i=1;i<n;i++){
        if(nums[i]>max){
            max=nums[i];
        }
    }
    return max;
}
int secondLargest(vector<int>&nums){
    int n=nums.size();
    int max=nums[0];
    int second_largest=-1;
    for(int i=1;i<n;i++){
        if(nums[i]>max){
            second_largest=max;
            max=nums[i];
        }
        else if((nums[i]<max)&&(nums[i]>second_largest)){
            second_largest=nums[i];
        }
    }
    return second_largest;
}
int smallest(vector<int>&nums){
    int n =nums.size();
    int min=nums[0];
    for(int i=1;i<n;i++){
        if(nums[i]<min){
            min=nums[i];
        }
    }
    return min;
}
int secondSmallest(vector<int>&nums){
    int n=nums.size();
    int min=nums[0];
    int second_smallest=-1;
    for(int i=1;i<n;i++){
        if(nums[i]<min){
            second_smallest=INT_MAX;
            min=nums[i];
        }
        else if((nums[i]>min)&&(nums[i]<second_smallest)){
            second_smallest=nums[i];
        }
    }
    return second_smallest;
}
int removeDuplicates(vector<int>&nums){
    int n=nums.size();
    set<int>s;
    for(int i=0;i<n;i++){
        s.insert(nums[i]);
    }
    int index=0;
    for(auto it:s){
        nums[index]=it;
        index++;
    }
    return index;
}
int removeDuplicates(vector<int>&nums){
    int n=nums.size();
    int i=0;
    for(int j=1;j<n;j++){
        if(nums[j]!=nums[i]){
            nums[i+1]=nums[j];
            i++;
        }
        return i+1;
    }
}
// This is the end of the first lecture of the array