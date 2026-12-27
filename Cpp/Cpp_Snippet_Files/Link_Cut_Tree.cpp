struct Node {
	int x;
	Node *l = 0;
	Node *r = 0;
	Node *p = 0;
	bool rev = false;

	Node() = default;
	Node(int v) : x(v) {}

	void push() {
		if (rev) {
			swap(l, r);
			if (l) l->rev ^= 1;
			if (r) r->rev ^= 1;
			rev = false;
		}
	}

	bool is_root() {
		return !p || (p->l != this && p->r != this);
	}
};

struct LCT {
	vector<Node> a;

	LCT(int n) {
		a.resize(n + 1);
		for (int i = 1; i <= n; i++) a[i].x = i;
	}

	void rot(Node *c) {
		Node *p = c->p;
		Node *g = p->p;

		if (!p->is_root()) {
			if (g->l == p) g->l = c;
			else g->r = c;
		}

		if (p->l == c) {
			p->l = c->r;
			if (p->l) p->l->p = p;
			c->r = p;
		} else {
			p->r = c->l;
			if (p->r) p->r->p = p;
			c->l = p;
		}

		p->p = c;
		c->p = g;
	}

	void splay(Node *c) {
		vector<Node*> st;
		Node *x = c;
		st.push_back(x);

		while (!x->is_root()) {
			x = x->p;
			st.push_back(x);
		}

		while (!st.empty()) {
			st.back()->push();
			st.pop_back();
		}

		while (!c->is_root()) {
			Node *p = c->p;
			Node *g = p->p;

			if (!p->is_root()) {
				rot((g->l == p) == (p->l == c) ? p : c);
			}

			rot(c);
		}
	}

	Node* access(int v) {
		Node *last = nullptr;
		Node *c = &a[v];

		for (Node *p = c; p; p = p->p) {
			splay(p);
			p->r = last;
			if (last) last->p = p;
			last = p;
		}

		splay(c);
		return last;
	}

	void make_root(int v) {
		access(v);
		a[v].rev ^= 1;
	}

	Node* find_root(int v) {
		access(v);

		Node *c = &a[v];
		c->push();

		while (c->l) {
			c = c->l;
			c->push();
		}

		splay(c);
		return c;
	}

	void link(int u, int v) {
		make_root(u);
		if (find_root(v) != &a[u]) {
			a[u].p = &a[v];
		}
	}

	void cut(int u, int v) {
		make_root(u);
		access(v);

		if (a[v].l == &a[u] && a[u].r == nullptr) {
			a[v].l = nullptr;
			a[u].p = nullptr;
		}
	}

	bool connected(int u, int v) {
		return find_root(u) == find_root(v);
	}
};
