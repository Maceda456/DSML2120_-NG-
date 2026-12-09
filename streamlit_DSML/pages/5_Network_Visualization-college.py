import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

st.title("Lab 6.1 - Network Visualization and Analysis")

# Graph Construction

G = nx.Graph()

G.add_edges_from([
    ("Alice", "Bob"),
    ("Alice", "Charlie"),
    ("Bob", "Charlie"),
    ("Charlie", "Diana"),
    ("Diana", "Eve"),
    ("Bob", "Diana"),
    ("Frank", "Eve"),
    ("Eve", "Ian"),
    ("Diana", "Ian"),
    ("Ian", "Grace"),
    ("Grace", "Hannah"),
    ("Hannah", "Jack"),
    ("Grace", "Jack"),
    ("Charlie", "Frank"),
    ("Alice", "Eve"),
    ("Bob", "Jack")
])

# Force-Directed Graph

st.header("1. Network Visualization")

pos = nx.spring_layout(G)

nx.draw(G, pos, with_labels=True, node_color='lightgreen', edge_color='gray')

st.pyplot(plt.gcf())
plt.close()

st.write("The network represents 10 students and 16 friendships.")

# Degree Centrality

st.header("2. Degree Analysis")

degree_centrality = nx.degree_centrality(G)
st.write("Degree Centrality:")

for node, score in degree_centrality.items():
    st.write(f"{node}: {score}")

st.write("Bob, Charlie, Diana, and Eve have the highest degree centrality. They each have four connections.")

# Betweenness Centrality

st.header("3. Centrality Measures")

betweenness_centrality = nx.betweenness_centrality(G)
st.write("Betweenness Centrality:")

for node, score in betweenness_centrality.items():
    st.write(f"{node}: {score}")

st.write("Bob has the highest betweenness centrality. He acts as a bridge between students.")

# Closeness Centrality

closeness_centrality = nx.closeness_centrality(G)
st.write("Closeness Centrality:")

for node, score in closeness_centrality.items():
    st.write(f"{node}: {score}")

st.write("Bob has the highest closeness centrality. He can reach other students through fewer connections on average.")

# Community Detection

st.header("4. Community Detection")

from networkx.algorithms.community import greedy_modularity_communities

communities = greedy_modularity_communities(G)
for i, community in enumerate(communities, 1):
    st.write(f"Community {i}: {list(community)}")

# Assign a unique color to each community

palette = ["tab:blue", "tab:orange", "tab:green", "tab:red", "tab:purple"]
node_to_comm = {}

for c_index, comm in enumerate(communities):
    for node in comm:
        node_to_comm[node] = c_index

# Build list of colors for drawing

community_colors = [palette[node_to_comm[n]] for n in G.nodes()]

# Draw graph again with community colors

plt.figure(figsize=(8,6))

nx.draw(
    G, pos, with_labels=True, node_size=3000,
    node_color=community_colors, edge_color="gray",
    font_size=10, font_weight="bold"
)

plt.title("Friendship Network Colored by Community")

st.pyplot(plt.gcf())
plt.close()

st.write("There are three friendship communities represented by different colors.")

# Eigenvector Centrality

st.header("5. Most Influential Person")

eigenvector_centrality = nx.eigenvector_centrality(G, max_iter=1000)
st.write("Eigenvector Centrality:")

for node, score in eigenvector_centrality.items():
    st.write(f"{node}: {score}")

# Visualizing Results

colors = ['red' if node == 'Diana' else 'green' for node in G.nodes()]

nx.draw(
    G, pos, with_labels=True, node_size=3000, node_color=colors,
    edge_color='gray', font_size=10, font_weight='bold'
)

plt.title("Friendship Network with Influential Node Highlighting")

st.pyplot(plt.gcf())
plt.close()

st.write("Diana has the highest eigenvector centrality. She is highlighted in red because her connections to other influential students suggest that she could be influential in spreading information.")
 
