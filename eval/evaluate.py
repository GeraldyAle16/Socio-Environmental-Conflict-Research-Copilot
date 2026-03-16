import json
import os
import sys
from pathlib import Path
from tqdm import tqdm

sys.path.insert(0, str(Path(__file__).parent.parent))
from src.rag_pipeline import RAGPipeline

def load_questions(filepath="eval/questions.json"):
    with open(filepath, "r", encoding="utf-8") as f:
        return json.load(f)

def evaluate():
    print("Starting evaluation...")
    questions = load_questions()
    pipeline = RAGPipeline()
    
    results = []
    strategy = "v1"
    
    for q in tqdm(questions, desc="Evaluating questions"):
        question_text = q["question"]
        try:
            answer, chunks = pipeline.query(question=question_text, strategy=strategy)
            results.append({
                "id": q["id"],
                "type": q["type"],
                "question": question_text,
                "expected_mention": q["expected_mention"],
                "answer": answer,
                "chunks_used": len(chunks)
            })
        except Exception as e:
            print(f"Error evaluating question '{q['id']}': {e}")
            results.append({
                "id": q["id"],
                "error": str(e)
            })
            
    os.makedirs("eval/results", exist_ok=True)
    with open("eval/results/evaluation_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4)
        
    print("\nEvaluation complete! Results saved to eval/results/evaluation_results.json")
    
if __name__ == "__main__":
    evaluate()
