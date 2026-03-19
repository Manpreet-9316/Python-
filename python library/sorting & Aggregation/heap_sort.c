#include <stdio.h>

void swap(int *x, int *y){
    int temp = *x;
    *x = *y;
    *y = temp;
}

void heapify(int arr[], int size, int i){
    if (size == 1){
        return ;
    }

    int largest = i; 
    int L_child = 2*i +1;
    int R_child = 2*i +2;
    if(L_child < size && arr[L_child] > arr[largest]){
        largest = L_child;
    }
    if(R_child < size && arr[R_child] > arr[largest]){
        largest = R_child;
    }

    if (largest != i){
        swap (&arr[i], &arr[largest]);
        heapify(arr, size, largest);
    }
}

void heap_sort(int arr[], int size){
    for (int i= size/2 -1; i >= 0; i--){
        heapify(arr, size, i);
    }

    for(int i= size-1; i >= 0; i--){
        swap(&arr[0], &arr[i]);
        heapify(arr, i, 0);
    }

} 

void display(int arr[], int size){
    
    for(int i= 0; i < size; i++){
        printf("%d ", arr[i]);
    }
}

int main(){
    int arr[] = {10, 12, 8, 6, 4, 9};
    int size = sizeof(arr)/sizeof(arr[0]);
    printf("Before sort :- ");
    display(arr, size);
    heap_sort(arr, size);
    printf("\nAfter sort :- ");
    display(arr, size);
    return 0;
}