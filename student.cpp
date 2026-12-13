#include<iostream>
#include<string>
using namespace std;
int main(){
    string name, Class;
    long regNo;
    int LYS=2024/25, semester =1;

    cout <<"Enter your names:";
    getline(cin, name);
    cout <<"Enter your registration number:";
    cin  >>regNo;
    cout <<"Class:";
    getline(cin, Class);

    cout <<"===STUDENT DETAILS==="<<endl;
    cout <<"Full names:"<<name<<endl;
    cout <<"Registration number:"<<regNo<<endl;
    cout <<"Class:"<<Class<<endl;
    cout <<"last Year of study:"<<LYS<<endl;

    cout <<"Status= PASS"<<endl;
    
    return 0;
}
