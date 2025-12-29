from evaluator import evaluate
import requests

def main():
    result = evaluate(
        question="What is Kubernetes pod scaling?",
        context="Kubernetes scales pods using controllers...",
        answer="Pods are scaled by increasing replicas."
    )
    print(result)

if __name__ == "__main__":
    main()

