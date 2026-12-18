class Solution {
    public int maxWidthRamp(int[] nums) {
        int result = 0;

        for(int i = 0; i < nums.length; i++) {
            for(int j = i + 1; j < nums.length; j++) {
                if(nums[i] <= nums[j])
                    result = Math.max(j - i, result);
            }
        }
        return result;
    }
}
