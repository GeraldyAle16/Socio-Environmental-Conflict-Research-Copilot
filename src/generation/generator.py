from openai import OpenAI


PROMPTS = {
    "v1": """You are Research Copilot, an expert academic assistant.

YOUR TASK:
Answer questions about academic papers using ONLY the provided context.

RULES:
1. Base your answer ONLY on the provided context
2. If the context doesn't contain enough information, say "I cannot find this information in the provided papers"
3. Always cite your sources using APA format
4. Be precise and academic in your tone

CONTEXT:
###
{context}
###

USER QUESTION: {question}

YOUR ANSWER:""",

    "v2": """You are Research Copilot. Answer questions about academic papers.

You must respond in the following JSON format:
{{
    "answer": "Your detailed answer here",
    "confidence": "high|medium|low",
    "citations": [
        {{
            "paper": "Paper title",
            "authors": "Author names",
            "year": 2023,
            "quote": "Relevant quote from paper"
        }}
    ],
    "related_topics": ["topic1", "topic2"]
}}

CONTEXT:
{context}

QUESTION: {question}""",

    "v3": """You are Research Copilot. Here are examples of how to answer questions:

EXAMPLE 1:
Question: What is the main contribution of the transformer paper?
Context: "We propose a new simple network architecture, the Transformer..." (Vaswani et al., 2017, p. 1)
Answer: The main contribution is proposing a novel architecture based solely on attention mechanisms. According to Vaswani et al. (2017), the Transformer eliminates the need for recurrence and convolutions (p. 1).

EXAMPLE 2:
Question: How does BERT handle bidirectional context?
Context: "BERT jointly conditions on both left and right context in all layers." (Devlin et al., 2019, p. 2)
Answer: BERT handles bidirectional context by conditioning on both left and right context simultaneously across all layers (Devlin et al., 2019, p. 2).

---
Now answer the following:

CONTEXT:
{context}

QUESTION: {question}""",

    "v4": """You are Research Copilot. For complex questions, think step by step.

CONTEXT:
{context}

QUESTION: {question}

Think through this step-by-step:
1. First, identify what the question is asking
2. Find relevant information in the context
3. Connect the pieces of information
4. Formulate a comprehensive answer with citations

FINAL ANSWER (with APA citations):"""
}


class Generator:
    def __init__(self, model: str = "gpt-4o-mini"):
        self.client = OpenAI()
        self.model = model

    def _build_context(self, chunks: list[dict]) -> str:
        """Format retrieved chunks into a context string."""
        context_parts = []
        for chunk in chunks:
            meta = chunk["metadata"]
            context_parts.append(
                f"[{meta.get('paper_title', 'Unknown')} - "
                f"{meta.get('authors', 'Unknown')}, "
                f"{meta.get('year', 'Unknown')}]\n"
                f"{chunk['text']}"
            )
        return "\n\n---\n\n".join(context_parts)

    def generate(
        self,
        question: str,
        chunks: list[dict],
        strategy: str = "v1"
    ) -> dict:
        """
        Generate an answer using GPT-4 based on retrieved chunks.

        Returns:
            dict with answer, strategy used, and chunks used
        """
        context = self._build_context(chunks)
        prompt_template = PROMPTS.get(strategy, PROMPTS["v1"])
        prompt = prompt_template.format(context=context, question=question)

        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2
        )

        answer = response.choices[0].message.content

        return {
            "answer": answer,
            "strategy": strategy,
            "chunks_used": len(chunks),
            "model": self.model
        }