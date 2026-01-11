This project explores the capabilities of pretrained BERT model for Question and Answering task.

This model is downloaded from Hugging Face database and the model used for this project is: 'deepset/roberta-base-squad2'.

Questions along with their respective context in pairs is fed to the model. The model explores the context to generate answer for the question provided by the user.

The text in the context is assigned with tokens and the BERT model, which is designed using Transformer architecture, generates answers by using this tokenization method.

Holding onto the start logits and end logits, various outcomes along with the confidence levels (probability value) are generated.

The logit pair with highest confidence value (spotted using argmax command) is considered as output by the BERT model.

This project explores two different methods to generate answers: (1) without pipeline and (2) with pipeline.


Future work:

1. Further exploration into Transformer architecture for custom training

2. Currently, the questions provided are pre-defined. This can be enhanced by making it interactive with user. 