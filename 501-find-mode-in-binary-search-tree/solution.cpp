#include <vector>

using namespace std;

struct TreeNode {
    int val;
    TreeNode* left;
    TreeNode* right;
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
};

class Solution {
public:
    /**
     * @brief Finds all modes (most frequent values) in a BST using inorder traversal.
     * Inorder visits BST values in sorted order, so duplicates are consecutive.
     */
    vector<int> findMode(TreeNode* root) {
        vector<int> result;
        int curCount = 0, maxCount = 0;
        TreeNode* prev = nullptr;

        function<void(TreeNode*)> inorder = [&](TreeNode* node) {
            if (!node) return;
            inorder(node->left);

            curCount = (prev && prev->val == node->val) ? curCount + 1 : 1;
            if (curCount > maxCount) { maxCount = curCount; result = {node->val}; }
            else if (curCount == maxCount) { result.push_back(node->val); }
            prev = node;

            inorder(node->right);
        };

        inorder(root);
        return result;
    }
};
