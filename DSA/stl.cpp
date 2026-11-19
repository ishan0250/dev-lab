#include <bits/stdc++.h>
using namespace std;
void ExplainPair(){
    pair<int,int> p={1,3};
    cout<<p.first<<" "<<p.second<<endl;

    pair<int,pair<int,int>> a={1,{3,4}};
    cout<<a.first<<" "<<a.second.first<<" "<<a.second.second<<endl;
    
    pair<int,int> arr[]={{1,2},{3,4},{5,6}};//pair array
    cout<<arr[0].first<<arr[0].second<<endl;

}
void explainVector(){
    //You can always increase the size even if you have declated it (its dynamic in nature)
    vector <int> v;
    v.push_back(2);
    v.emplace_back(1);
    //Both are similar,Emplace back dynamically increases the size and pushes the element into the vector container
    vector<pair<int,int>> vec;
    vec.push_back({3,4});
    vec.emplace_back(5,6);
    //push back requires curly braces

    vector<int>v(5,100);
    //A container of size 5 containining 5 instances of 100

    vector<int>v(5);
    //A container of size 5 with instances of zero or any othettr garbage value will be created
    vector<int>v1(5,10);
    vector<int>v2(v1);
    //copying v1 in v2

    //------------Iteratorr----------
    vector<int>va={10,20,30,40,50};
    vector<int>::iterator it=va.begin();//points to the memory address of the first element
    //iterator points to the memory address
    it++;//next memory address
    cout<<*(it)<<" ";//will print the elemnt of that specific memory address
    //v={10,20,30,40,50}
    vector<int>::iterator it=va.end();//end pionts to the momemory loaction right after the last element
    //it-- will point ot memory address of last element
    cout<<v.back();//prinys the lst element
    for(auto it=v.begin();it!=v.end();it++){
        cout<<*(it)<<" ";
    }
    for(auto it:v){
        cout<<it<<" ";
    }
    //functions 
    v.erase(v.begin()+1);
    v.erase(v.begin()+2,v.begin()+4);
    vector<int>v(2,100);
    v.insert(v.begin(),300);//{300,100,100}
    v.insert(v.begin()+1,20);//{300,20,100,100}
    v.insert(v.begin()+1,2,10);//{300,10,10,20,100,100}iserted 2 instance of 10 at index 1
    vector<int>vec(2,50);
    v.insert(v.begin(),vec.begin(),vec.end());//{50,50,300,10,10,20,100,100}
    cout<<v.size();
    v.pop_back();//deletes the last element
    v.swap(vec);
    //v={50,50},vec={50,50,300,10,10,20,100,100}
    v.clear();
    cout<<v.empty();
    sort(v.begin(),v.end());
    reverse(v.begin(),v.end());
    
}
void explainList(){
    list<int>ls;
    ls.push_back(2);
    ls.emplace_back(4);
    ls.push_front(5);
    ls.emplace_front(7);
    //rest functions are same as vectors
    //begin,end,rbegin,rend,sort,reverse,size,swap,insert,erase
}
void explainDqueue(){
    deque<int>d;
    d.push_back(1);
    d.push_front(2);d.emplace_back(3);d.emplace_front(4);d.pop_back();d.pop_front();d.back();d.front();
    //rest functions are same as vectors
    //begin,end,rbegin,rend,sort,reverse,size,swap,insert,erase
}
void explainStack(){
    stack<int>st;
    stack<int>s2;
    st.push(1);
    st.push(2);
    st.push(3);
    st.push(4);
    cout<<st.top();
    cout<<st.size();
    cout<<st.empty();
    st.swap(s2);
}
void explainQueue(){
    //FIFO pop WILL delte first element
    queue<int>q;
    q.push(1);
    q.push(12);
    q.emplace(8);
    q.back()+=5;
    cout<<q.back();//prints13
    //q={1,12,13}
    cout<<q.front();//prints 1
    q.pop();//{12,13}
    //size,swap,empty same as stack

}
void explainprioRityQueue(){
    priority_queue<int>pq;
    pq.push(5);//Largest element stays at the top 
    pq.push(2);
    pq.push(8);//{8,5,2}
    pq.emplace(10);//{10,8,5,2}
    cout<<pq.top();//O(1)
    pq.pop();//topmost elemnet is deleteed O(logN)
    pq.size();
    pq.empty();//swapis also there
    //MINIMUM Priority Queue
    priority_queue<int,vector<int>,greater<int>>pq;
    pq.push(5);//O(logN){5}
    pq.push(2);//{2,5}//{2,5,8}
    pq.push(8);//{2,5,8,10}
    pq.emplace(10);
    cout<<pq.top();//prints 2
}

void explainSet(){
    set<int>s1;
    s1.insert(1);
    s1.insert(9);
    s1.emplace(7);
    s1.insert(1);//nNOOOOOOOO
    s1.insert(3);
    s1.insert(8);//{1,3,7,8,9} Sorted and Unique
    s1.begin();//iterator pointing to the begining of set
    s1.end();//iterator points to right after the end
    //Insert functionality can be used as vectors
    //size(),empty(),swap()
    auto it=s1.find(3);//iterator points to 3
    it=s1.find(6);
    //if an elemnt is not in the set then it will return set.end();
    //An iterrator pointing toright after the end
    s1.erase(5);
    auto i2=std::next(s1.begin(),2);
    s1.erase(s1.begin(),i2);
    // 4. Checking existence: s1.count()
    // Returns 1 if element exists, 0 if it doesn't
    int hasEight = s1.count(8); // returns 1
    // 6. Binary Search Helpers (Very Important for Contests!)
    // lower_bound(x) -> Returns iterator to first element >= x
    // upper_bound(x) -> Returns iterator to first element > x
    auto lb = s1.lower_bound(7); // Points to 7
    auto ub = s1.upper_bound(7); // Points to 8
}
void explainMultiset(){
    //SAME AS SET
    //ONLY STORES STORES DUPLICATE ELMENYTS ALSO
    multiset<int>ms;
    ms.insert(1);
    ms.insert(2);
    ms.insert(1);//{1,1,1,2,2}
    ms.insert(2);
    ms.erase(1);//will erase all 1s
    int cnt=ms.count(2);//NUmber of occcurences of 2
    ms.erase(ms.find(2));
    //it will earse only one 2 cuz ms.find() points to the adrres of the first occurence of 2
    auto it=std::next(ms.find(2),1);
    ms.erase(ms.find(2),it);
}
void explainUnorderedSet(){
    //Everyything is similar to set
    unordered_set<int>s1;
    //lower and upper bound functions do not work here 
}
void explainMap(){
    map<int,int>mp;
    map<int,pair<int,int>>mp;
    map<pair<int,int>,int>mp;
    //key or value can be of any datatype 
    // map stores unique keys in asorted order
    //SORTEED ORDER OF KEYS 
    mp[1]=2;
    mp.insert({2,4});
    mp.emplace({3,7});
    mp[{2,4}]=10;//key is apair and value is integer
    mp[4]={7,8};
    for(auto it:mp){
        cout<<it.first<<": "<<it.second<<endl;
    }
    cout<<mp[1];//prints 2
    cout<<mp[5];//prints zero cuz key 5 doesn't exist
    auto it =mp.find(3);
    cout<<*(it).first<<": "<<*(it).second<<"\n";

}
void explainMultimap(){
    //everything same as maps,only it can store multiple arrays
    //only map(key) cannot be used here
    //duplicate keys camn be stored
}
void explainUnorderedMap(){
    //same as set and unordered set difference
}
void explainSort(){
    int a[4]={9,4,6,3};
    sort(a,a+n);
    sort(a,a+4);
    sort(v.begin(),v.end());//for vector
    sort(a,a+n,greater<int>);// sorting in the descending order using comparartor
    pair<int,int>a[]={{1,2},{2,1},{4,1}};
    //sort according to increasing second element
    //if second elementis same then sort it according to thefirst element in descending order

    sort(a,a+n,comp);
    int num=7;//7=111
    int cnt=__builtin_popcount();// how many 1s are there 
    long long num=23544664;
    int cnt=__builtin_popcountll();// its long long

    string s="123";
    sort(s.begin(),s.end());
    //to print all the permutations of a string its important to sort it 
    do{
        cout<<s<<endl;
    }while(next_permutation(s.begin(),s.end()));
    int maxi=*(max_element)(a,a+n);
}
bool comp(pair<int,int>p1,pair<int,int>p2){
    if(p1.second<p2.second) return true;
    if(p1.second>p2.second) return false;
    if(p1.second==p2.second){
        if(p1.first>p2.first) return false;
        return false;
    }
}
// wheneber wrting a comparator just analyse two pairs forget about the array for that momnet
//if comp return false it swaps internally
