struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    /**
     * @brief Counts nodes in a complete binary tree in O(log^2 n).
     * Compares left and right heights: if equal the left subtree is perfect
     * (2^h - 1 nodes), otherwise the right subtree is perfect one level shorter.
     */
    int countNodes(TreeNode* root) {
        if (!root) return 0;
        int leftH = 0, rightH = 0;
        TreeNode* l = root, *r = root;
        while (l) { ++leftH;  l = l->left; }
        while (r) { ++rightH; r = r->right; }
        if (leftH == rightH)
            return (1 << leftH) - 1;  // perfect binary tree
        return 1 + countNodes(root->left) + countNodes(root->right);
    }
};
