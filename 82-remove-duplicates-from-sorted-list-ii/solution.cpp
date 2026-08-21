/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
class Solution {
public:
    ListNode* deleteDuplicates(ListNode* head) {
        if (!head) return head;

        unordered_map<int, int> freq;
        ListNode* ptr = head;
        while (ptr) {
            if (freq.count(ptr->val)) {
                freq[ptr->val] = 1;
            } else {
                freq[ptr->val] = -1;
            }
            ptr = ptr->next;
        }

        ListNode dummy(0);
        dummy.next = head;
        ListNode* prev = &dummy;
        ptr = head;

        while (ptr) {
            if (freq[ptr->val] == 1) {
                prev->next = ptr->next;
            } else {
                prev = ptr;
            }
            ptr = ptr->next;
        }

        return dummy.next;
    }
};
