from graphviz import Digraph

def generate_flowchart(steps):
    dot = Digraph(comment='Flowchart')

    # Create all nodes first
    for step in steps:
        shape = 'diamond' if step['type'] == 'decision' else 'box'
        dot.node(str(step['id']), step['text'], shape=shape)

    # Then create edges
    for i, step in enumerate(steps):
        if step['type'] == 'decision':
            if 'yes' in step:
                dot.edge(str(step['id']), str(step['yes']), label='Yes')
            if 'no' in step:
                dot.edge(str(step['id']), str(step['no']), label='No')
        else:
            if 'next' in step:
                dot.edge(str(step['id']), str(step['next']))
            elif i < len(steps) - 1:
                # automatic sequential connection
                dot.edge(str(step['id']), str(steps[i+1]['id']))

    dot.render('flowchart', format='png', cleanup=True)
    print("Flowchart saved as flowchart.png")
