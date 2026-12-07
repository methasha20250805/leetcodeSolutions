class Solution {
    public int reverse(int x) {

        int reversed = 0;

        while (x != 0) {

            // Extract the last digit
            int digit = x % 10;

            // Remove the last digit
            x = x / 10;

            // Check positive overflow
            if (reversed > Integer.MAX_VALUE / 10 ||
                (reversed == Integer.MAX_VALUE / 10 && digit > 7)) {
                return 0;
            }
            else{

            // Check negative overflow
               if(reversed < Integer.MIN_VALUE / 10 ||
                (reversed == Integer.MIN_VALUE / 10 && digit < -8)) {
                return 0;
            }}

            // Build the reversed number
            reversed = reversed * 10 + digit;
        }

        return reversed;
    }
}
