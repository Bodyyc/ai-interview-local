# Interview transcript

## Candidate

Start an interview.

## Interviewer

I’ll use the AI interview skill and review the local course materials before asking the first question.

## Interviewer

We’ll do a five-minute entry-level AI practice interview, one question at a time. If your timer reaches five minutes, say **finish interview** and I’ll give you feedback.

**Question 1.** How does generative AI differ from classification AI?

## Candidate

Generative AI creates new context such as text, images or code. Classification AI analyzes existing data and assigns it to predefined categories

## Interviewer

**Question 2.** How does an autoregressive language model generate a sentence one token at a time?

## Candidate

Its predicts the next token based on the input and previously generated tokens. 

## Interviewer

**Question 3.** Why can a language model give a fluent, confident answer that contains a fabricated citation?

## Candidate

Because it predicts tokens based on learned patterns rather than verifying factual accuracy. Its what we also call hallucinations 

## Interviewer

**Question 4.** In an LLM application that uses a tool to look up an order’s current status, what happens between the model deciding it needs that information and receiving the lookup result?

## Candidate

It generates a tool call containing the required parameters, such as an order ID. The application executes the tool and retrieves the order status and passes the result back to the model. It then uses that to generare an informed response. 

## Interviewer

**Question 5.** An accounting team plans to use an LLM to extract invoice totals. How would you test whether the system is reliable enough to use in that workflow?

## Candidate

I would test the moidel on a set of invoices with known correct totals and compare its outputs against them 

## Interviewer

You answered all five questions and showed a solid entry-level understanding of how LLMs generate text, why they hallucinate, and how applications connect them to external tools. Your main area for improvement is turning a sound evaluation idea into a measurable decision about whether a system is ready to use.

| Question | Rating | Feedback |
|---|---|---|
| 1. Generative vs. classification AI | Accurate | You correctly distinguished generating content such as text, images, or code from assigning inputs to predefined categories. “Content” is the precise term for the output you described. |
| 2. Autoregressive generation | Accurate | You identified both inputs to each prediction: the original input and previously generated tokens. Each selected token is appended before the model predicts the next one. |
| 3. Fabricated citations | Accurate | You correctly linked hallucinations to learned patterns and explained why fluent text can contain claims the model has never verified. |
| 4. Tool calling | Accurate | You correctly assigned responsibilities. The model generates the call and its arguments, the application executes the lookup, and the model receives the result and uses it to answer. |
| 5. Evaluating invoice extraction | Partial | Comparing outputs with known correct totals is the right foundation. To decide whether the workflow is ready, define which invoices the test should represent, what counts as a correct extraction, and what error rate is acceptable. For example, count a wrong or missing amount as a failure and measure performance on invoices that show both a subtotal and a grand total. |

**Prioritized review**

1. **Define what counts as correct before testing.** For invoice extraction, specify how to score a correct amount, the wrong total field, and a missing output. *LLM as a Judge: Scaling AI Evaluation Strategies*, 00:51 and 01:14.
2. **Turn the test results into a rollout decision.** Use representative invoices, report results by invoice type, and set an acceptance threshold based on how the output will be used. *What are Large Language Model Benchmarks?*
3. **Practice explaining when fluent output needs verification.** Use a citation as the example and explain what evidence would establish that it exists and supports the claim. Anthropic Academy, *AI Capabilities and Limitations*, “Next Token Prediction,” and *Why Large Language Models Hallucinate*, 01:13.

I can save the complete interview and feedback to `transcripts/local_interview.md` if you’d like.
