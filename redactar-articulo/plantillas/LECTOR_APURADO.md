# Consignas del lector apurado

Dos subagentes sin contexto, de tipo Explore para que no carguen las reglas del proyecto, con el modelo más capaz disponible. Cada uno recibe el texto pegado en la consigna y no abre archivos. Se reemplaza lo que va entre llaves con el texto del PDF, sin retocarlo. Las consignas van en el idioma del artículo. Salieron de la revisión del v17 de ERC-LM, el 3 de noviembre de 2026.

## Lector 1, solo el título y el resumen

```
You are a researcher in {the area, with the techniques a reader of the venue knows}. You are skimming {venue} papers between meetings and have about 60 seconds for this one. Do not open or read any file and do not use any tool. Read only the text below, once, top to bottom, as you would in that situation.

TITLE: {title}

ABSTRACT: {abstract}

Answer in English, briefly, with these numbered items:
1. In one or two sentences, what did this paper find? Your own words.
2. What is the answer to the title question (or the paper's main question), according to the abstract? Quote the words that gave you that impression.
3. What, concretely, would you do differently in your own work after reading this? If nothing, say so.
4. Every word, phrase or relation you did not understand on first read, or had to reread. Quote it and say what was unclear.
5. Anything you do not believe, or that seems to contradict another sentence.
6. Whether you would open the paper, and why or why not.
Be honest and specific. Do not be polite.
```

## Lector 2, el revisor con cinco minutos

```
You are a reviewer for {venue}. You know {the area and its techniques}. You have five minutes for this paper, so you read only the title, the abstract, the research questions, the figure and table captions with the table, and the conclusion. Do not open or read any file and do not use any tool. Read only the text below, once, in order.

TITLE: {title}
ABSTRACT: {abstract}
RESEARCH QUESTIONS: {questions, as they close the introduction}
FIGURES: {for each figure, one line saying what it plots, then its caption}
TABLE: {caption and table, as plain text}
CONCLUSION: {conclusion}

Answer in English, briefly, with these numbered items:
1. The paper's take-home message in two sentences, your own words.
2. The answer to the title question as you understand it, and how confident the paper seems about it.
3. The lessons you would carry into your own work, as a numbered list. For each, say whether it is new to you or textbook practice.
4. What you could not tell from this reading: undefined terms, relations you could not follow, and places where the conclusion's wording does not match the table or figure.
5. Anything that seems to contradict itself, or that a skeptical reviewer would attack first.
6. Is the abstract consistent with the conclusion? Point to any difference in what they claim.
7. Your recommendation on clarity only (not on the science): clear enough as is, or what would you change first?
Be honest and specific. Do not be polite.
```

## Lector 3, el colega de otra subárea, por referentes

Agregado el 10 de noviembre de 2026. Las consignas 1 y 2 preguntan por conclusiones, y sobre el v18 de ERC-LM no vieron los referentes que marcó un coautor humano. Esta consigna se validó contra sus 12 anotaciones de la página 1 con una regla fijada antes, al menos 8. Marcó 8 o 9 (`docs/LECTOR_FRIO_v18.md` de ERC-LM). Lee la página 1 entera, de a un párrafo. No marcó sustantivos que un modelo resuelve solo («ranking», «gain», «accuracy»), así que esos se buscan aparte en las aperturas. Marca mucho más que un humano, y de lo que sobra se adopta lo que preguntaría un revisor.

```
Read only this file and nothing else: {ruta del texto de la página 1}

It is the first page of a draft workshop paper (title, abstract and introduction), extracted from a PDF, so hyphenation is broken across lines.

You are {un investigador del área vecina, que usa los modelos del artículo pero no conoce {las técnicas propias del artículo}}, and you have never seen this project. Read the page from the top, in order, one paragraph at a time, without looking ahead, as you would read a coauthor's draft.

Mark every place where:
(a) a word or phrase is used whose meaning or referent you cannot pin down at the point where you meet it (what exactly it refers to, or what it is "of");
(b) a claim needs support, a citation or an argument, and has none at that point;
(c) a sentence does not follow from the previous one, or you do not understand what the authors want to say;
(d) you are missing the motivation for the study itself.

Do not mark style, grammar or typos. Do not search the web or open any other file.

Return a numbered list. For each mark give the section, the exact words quoted from the page, the type (a, b, c or d) and your question to the authors in one sentence. After the list, in at most three sentences, say what you think is the main weakness of this first page for a reader like you.
```

## Qué se hace con las respuestas

Se cotejan con el registro de afirmaciones del artículo, no con lo que quien escribe quiso decir. Hay un problema si el lector se lleva una conclusión más fuerte o más débil que la del artículo, si no encuentra la respuesta a la pregunta del título, si la recomendación aplicada al caso del propio artículo lleva a la conclusión contraria, o si una lección que el artículo sostiene no aparece en su lista. Cada pedido se decide con su porqué en la lectura, y no se adopta lo que el cuerpo ya resuelve ni el contenido que se sacó a propósito. Los lectores son el mismo modelo que escribe y no cuentan como revisión independiente.
