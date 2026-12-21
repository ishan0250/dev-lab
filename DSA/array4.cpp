#include <bits/stdc++.h>
using namespace std;

// Brute force 
int lengthofLongestsubrraywithsumK(vector<int>nums,int k){
    int maxLength=0;
    int n=nums.size();
    for(int i=0;i<n;i++){
        long long  sum=0;
        for(int j=i;j<n;j++){
            sum+=nums[j];
            if(sum==k){
                maxLength=max(maxLength,j-i+1);
            }
        }
        
    }
    return maxLength;
}
// Better solution

int lengthofLongestsubrraywithsumK(vector<int>nums,int k){
    int maxLength=0;
    int n=nums.size();
    map<long long,int>prefixSummap;
    long long sum=0;
    for(int i=0;i<n;i++){
        // Step 1: Extend the running prefix sum to include the current element
        sum+=nums[i];
        if(sum==k){
            // --- IF CONDITION 1: Subarray starts at index 0 ---
            // Checks if the entire prefix [0 ... i] adds up to k.
            // Needed because there is no earlier index before 0 stored in preSummpp to subtract.
            // Its length is simply i + 1 (since indexing is 0-based).
            maxLength=i+1;
        }
        long long rem=sum-k;
        // Step 2: Calculate the required earlier prefix sum
            // If sum(0..i) - sum(0..j) == k, then the subarray (j+1 .. i) has sum exactly k.
            // Rearranging gives: sum(0..j) = sum - k. We call this target '
        if(prefixSummap.find(rem)!=prefixSummap.end()){
            // --- IF CONDITION 2: Subarray starts in the middle (after index 0) ---
            // Checks if 'rem' has appeared at some earlier index j.
            // If it exists, the subarray from index (j + 1) to i sums to k.
            // Length = i - j = i - preSummpp[rem].
            // Note: We use .find() instead of preSummpp[rem] directly, because accessing a
            // missing key with [] would accidentally insert it into the map with value 0.
            int length=i-prefixSummap[rem];
            maxLength=max(length,maxLength);
        }

        // --- IF CONDITION 3: Protect the earliest index (Crucial for 0s & Negatives) ---
            // Only store 'sum' if it has NEVER been seen before.
            // If 'sum' repeats later (because elements in between cancelled out via 0s or negatives),
            // overwriting the old index with the newer, larger index 'i' would make future
            // subarrays SHORTER instead of LONGER. Keeping the leftmost index maximizes (i - j).
        if(prefixSummap.find(sum)==prefixSummap.end()){
            prefixSummap[sum]=i;
        }
    }
    return maxLength;
}
// nums = [2, 0, 0, 3] and k = 3:At i = 0, sum = 2. Not in map $\rightarrow$ store preSummpp[2] = 0.At i = 1, sum = 2. Already in map $\rightarrow$ the 3rd if skips overwriting it, keeping index 0.At i = 2, sum = 2. Already in map $\rightarrow$ still keeps index 0.At i = 3, sum = 5, so rem = 5 - 3 = 2.Length = 3 - preSummpp[2] = 3 - 0 = 3 (subarray [0, 0, 3]).Without the 3rd if, preSummpp[2] would have been overwritten to 2, giving length 3 - 2 = 1 (just [3])—which is wrong.


// Mothis is the time for optimal solution
// 