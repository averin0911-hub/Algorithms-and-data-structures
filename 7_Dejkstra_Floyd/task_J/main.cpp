#include <iostream>
#include <queue>
#include <vector>

using namespace std;

int main() {
    long N, K;
    cin >> N >> K;

    vector<vector<vector<long>>> edges(N + 1);
    for (long i = 0; i < K; i++) {
        long node1, node2, dist;
        cin >> node1 >> node2 >> dist;

        edges[node1].push_back({node2, dist});
        edges[node2].push_back({node1, dist});
    }
    long A, B;
    cin >> A >> B;

    priority_queue<vector<long>, vector<vector<long>>, greater<vector<long>>> heap;
    heap.push({0, A});

    vector<long> dict_dist(N + 1);
    vector<bool> processed(N + 1);
    for (long i = 1; i < (N + 1); i++) {
        dict_dist[i] = -1;
        processed[i] = false;
    }
    dict_dist[A] = 0;

    bool path_is_exist = false;
    while (!heap.empty()) {
        long current_dist = heap.top()[0];
        long current_node = heap.top()[1];
        heap.pop();

        if (processed[current_node] == true) {
            continue;
        }
        processed[current_node] = true;

        if (current_node == B) {
            path_is_exist = true;
            break;
        }

        for (vector<long>& neighbour : edges[current_node]) {
            long next_node = neighbour[0];
            long weight = neighbour[1];

            long new_dist = current_dist + weight;
            if (dict_dist[next_node] == -1 or new_dist < dict_dist[next_node]) {
                dict_dist[next_node] = new_dist;
                heap.push({new_dist, next_node});
            }
        }
    }

    if (path_is_exist) {
        cout << dict_dist[B] << '\n';
    }
    else {
        cout << -1 << '\n';
    }

    return 0;
}