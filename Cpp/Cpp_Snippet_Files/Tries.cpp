
class Trie {
public:
	unordered_map<char, Trie*> children;
	bool is_end = false;

	void add(const string& word) {
		Trie* node = this;
		for (char ch : word) {
			if (!node->children.count(ch)) {
				node->children[ch] = new Trie();
			}
			node = node->children[ch];
		}
		node->is_end = true;
	}

	bool contains(const string& word) const {
		const Trie* node = this;
		for (char ch : word) {
			if (!node->children.count(ch)) {
				return false;
			}
			node = node->children.at(ch);
		}
		return node->is_end;
	}

	void remove(const string& word) {
		vector<Trie*> nodes;
		Trie* node = this;
		for (char ch : word) {
			if (!node->children.count(ch)) return;
			nodes.push_back(node);
			node = node->children[ch];
		}
		node->is_end = false;
		for (int i = nodes.size() - 1; i >= 0; --i) {
			char ch = word[i];
			if (!nodes[i]->children[ch]->is_end && nodes[i]->children[ch]->children.empty()) {
				delete nodes[i]->children[ch];
				nodes[i]->children.erase(ch);
			}
		}
	}
};
