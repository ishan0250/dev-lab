#include <bits/stdc++.h>
using namespace std;
int countDigits(int Num){
    Num=abs(Num);
    if (Num==0) return 1;
    int count =0;
    while(Num>0){
        count++;
        Num=Num/10;
    }
    return count;
}

int countDigitsusingLog(int Num){
    Num=abs(Num);
    if(Num==0) return 1;
    int count=(int)(log10(Num)+1);
    return count;
}
int reversedNumber(int Num){
    if (Num==0){
        return 0;
    }
    int rev=0;
    while(Num>0){
        int lastDigit=Num%10;
        Num=Num/10;
        rev=rev*10+lastDigit;
    }
    return rev;
}
bool palindrome(int Num){
    int original=Num;
    if (Num==0){
        return true;
    }
    int rev=0;
    while(Num>0){
        int lastDigit=Num%10;
        Num=Num/10;
        rev=rev*10+lastDigit;
    }
    if(rev==original){
        return true;
    }
    else{
        return false;
    }
    
}
bool Armstrong(int Num){
    int original =Num;
    int sum=0;
    int len=countDigits(Num);
    while(Num>0){
        int lastdigit=Num%10;
        sum=sum+(int)pow(lastdigit,len);
        Num=Num/10;
    }
    if(sum==original) return true;
    else return false;
}
int printingAllDivisors(int Num){
    for(int i=1;i<(int)pow(Num,0.5)+1;i++){
        if(Num%i==0){
            cout<<i<<" ";
            if(i!=Num/i){
                cout<<Num/i<<" ";
            }
        }
    }

}


int main(){
    int c=countDigits(7789);
    int d=countDigitsusingLog(88890);
    bool Isarmstrong=Armstrong(153);
    bool Ispalindrome=palindrome(1331);
    int rev=reversedNumber(567);
    cout<<c<<' '<<d<<" "<<Isarmstrong<<" "<<rev<<" "<<Ispalindrome;
}
