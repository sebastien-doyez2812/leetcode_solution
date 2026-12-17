// Last updated: 17/12/2026 18:08:33
void merge(int* nums1, int nums1Size, int m, int* nums2, int nums2Size, int n) {
    int idx1 = m -1;
    int idx2 = n -1; 
    int writeIdx = m + n -1;
    while (idx2 >= 0){
        if ( idx1 >=0 && nums1[idx1] > nums2[idx2]){
            nums1[writeIdx] = nums1[idx1];
            writeIdx --;
            idx1 --;
        } 
        else
        {
            nums1[writeIdx] = nums2[idx2];
            writeIdx --;
            idx2 --;

        }
        
    }
}
