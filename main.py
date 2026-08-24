from nlp_processor import extract_structure
from flowchart_generator import generate_flowchart

import time

def main():
    print("Enter process description:")
    text = input()

    start_time = time.time()
    structure = extract_structure(text)
    end_time = time.time()

    # Metrics
    num_sentences = len(text.split('.'))
    num_steps = len(structure)

    decision_count = sum(1 for s in structure if s['type'] == 'decision')
    process_count = sum(1 for s in structure if s['type'] == 'process')

    processing_time = end_time - start_time

    print("\nMetrics:")
    print("Sentences:", num_sentences)
    print("Steps:", num_steps)
    print("Decisions:", decision_count)
    print("Processes:", process_count)
    print("Time:", processing_time)

    generate_flowchart(structure)
if __name__ == "__main__":
    main()
