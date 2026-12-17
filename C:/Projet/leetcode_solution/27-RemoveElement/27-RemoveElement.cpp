// Last updated: 17/12/2026 18:08:26
class Solution {
public:
    int removeElement(vector<int>& nums, int val) {
        int n = nums.size();
        int nb_elements = 0;

        for (int i = 0; i < n; i++) {
            if (nums[i] != val) {
                nums[nb_elements] = nums[i];  // Déplacer l'élément non égal à val
                nb_elements++;  // Augmenter le compteur
            }
        }
        return nb_elements;
    }
};
