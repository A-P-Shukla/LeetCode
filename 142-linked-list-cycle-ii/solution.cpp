struct ListNode {
    int val;
    ListNode* next;
    ListNode(int x) : val(x), next(nullptr) {}
};

class Solution {
public:
    /**
     * @brief Returns the node where the cycle begins using Floyd's algorithm.
     * Phase 1: detect meeting point inside cycle.
     * Phase 2: reset one pointer to head; advance both one step at a time —
     *          they meet at the cycle entry.
     */
    ListNode* detectCycle(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;

        // Phase 1: find meeting point
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) break;
        }
        if (!fast || !fast->next) return nullptr; // no cycle

        // Phase 2: find cycle entry
        slow = head;
        while (slow != fast) {
            slow = slow->next;
            fast = fast->next;
        }
        return slow;
    }
};
