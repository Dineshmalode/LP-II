public class FibonacciExample {

    public static List<Integer> generateFibonacci(Integer n) {
        List<Integer> fibSequence = new List<Integer>();

        if(n <= 0) return fibSequence; 

        fibSequence.add(0); 

        if(n == 1) return fibSequence;

        fibSequence.add(1); 

        for(Integer i = 2; i < n; i++) {
            Integer nextTerm = fibSequence.get(i-1) + fibSequence.get(i-2);
            fibSequence.add(nextTerm);
        }

        return fibSequence;
    }

    public static void printFibonacci(Integer n) {
        List<Integer> fib = generateFibonacci(n);
        System.debug('Fibonacci Sequence: ' + fib);
    }
}





//#Apexcode:


//FibonacciExample.printFibonacci(10);