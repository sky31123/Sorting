import java.util.Arrays;

public class bubbleSort{

    private static void bubbleSortArr(int[] arr) {
        for(int i=0; i<arr.length; i++)
        {
            boolean swap = false;
            for (int j=0; j<arr.length-1; j++){
                if(arr[j]>arr[j+1]){
                    int temp = arr[j];
                    arr[j] = arr[j+1];
                    arr[j+1] = temp;
                    swap = true;
                }
            }
            if(swap==false){
                //array is already sorted
                break;
            }
        }
    }
    public static void main(String[] args){
        int[] arr = {64, 34, 25, 12, 22, 11, 90};
        bubbleSortArr(arr);
        System.out.println("Sorted array");
        Arrays.stream(arr).forEach(n->System.out.print(n + " "));
        System.out.println("\n");
    }
}