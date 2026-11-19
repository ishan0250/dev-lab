#include <bits/stdc++.h>
using namespace std;
void printName(int i, int n){
    if(i>n) return ;
    cout<<"Ishansh"<<"\n";
    printName(i+1,n);
}

void printLinearly(int i,int n){
    if(i>n) return ;
    cout<<i<<" ";
    printLinearly(i+1,n);
}
void printing_Nto1(int i,int n){
    if(i<1) return;
    cout<<i<<"\n";
    printing_Nto1(i-1,n);
}
// USING BACKTRACKING 
// 1. Printing from 1 ton n without using previous recursive call method
void printLinearlyBacktr(int i,int n){
    if(i<1) return ;
    printLinearlyBacktr(i-1,n);
    cout<<i<<" ";
}
//2. Printing From N to 1
void printing_Nto1_Backtr(int i, int n){
    if(i>n) return;
    printing_Nto1_Backtr(i+1,n);
    cout<<i<<" ";
}
int main(){
    int n;
    cin>>n;
    printName(1,n);
    printLinearly(1,n);
    printing_Nto1(n,n);
    printLinearlyBacktr(n,n);
    printing_Nto1_Backtr(1,n);
    return 0;
}
