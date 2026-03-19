#include <iostream>
#include <algorithm>
using namespace std;

int partition(int arr[], int start, int end){
    int idx = start-1, pivot = arr[end];  

    for(int j = start; j < end ; j++){
        if(arr[j] <= pivot){
            idx++;
            swap(arr[j], arr[idx]);
        } 
    }

    idx++;
    swap(arr[end], arr[idx]);
    return idx;
}

void quick_sort(int arr[], int start, int end){
    if (start < end){
        int pivtIdx = partition(arr, start, end);

        quick_sort(arr, start, pivtIdx -1 );
        quick_sort(arr, pivtIdx +1, end );
    }

}


int main(){
    int arr[] = {5,2,6,4,1,3};
    int size = sizeof(arr)/ sizeof(arr[0]) ; 
    quick_sort(arr, 0, size-1);

    for(int val : arr){
        cout<< val << " ";
    }
    cout<< endl;
    return 0;
}