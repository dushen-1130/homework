# 课程音频转写结果（英文）

**音频文件：** 斯坦福llm01.m4a
**转写时间：** 6112.68 秒

---

[00:00:00 - 00:00:13] Cool. Hello everyone and welcome to CME 295, Transformers and large language models.

[00:00:13 - 00:00:19] So my name is Afshin and I will be teaching this class with Sherwin who's in the back.

[00:00:19 - 00:00:28] And before I start, I'm just going to introduce ourselves. So we're twin brothers and we actually

[00:00:28 - 00:00:33] had kind of a similar background. So we both went to a school in France called

[00:00:33 - 00:00:40] Saint-Paul-Paris and then we each went our way. So on my end, I went to MIT and then Sherwin went

[00:00:40 - 00:00:49] to Stanford to do the CME Masters program. And after that, I guess our industry background is

[00:00:49 - 00:00:55] very similar as well. So I first went to Uber and then Sherwin came to Uber as well and then

[00:00:55 - 00:01:01] Sherwin left to Google. I went to Google and then very recently I joined Netflix and Sherwin

[00:01:01 - 00:01:08] joined Netflix as well. And we've been working on large language models. So yeah, I guess we have

[00:01:08 - 00:01:16] like technical backgrounds and mostly oriented towards LLMs. Okay, so why are we doing this class?

[00:01:17 - 00:01:23] So since 2020, Sherwin and I have been specializing in NLP and we've been giving this class

[00:01:24 - 00:01:32] in the format of a workshop that was done in a yearly basis. So in 2021, 2022, 2023, 2024,

[00:01:33 - 00:01:41] child GPD came in 2022 and suddenly there was a lot of interest for LLMs. And so it's actually

[00:01:41 - 00:01:50] last spring that we started to offer this class as a Stanford course that is now called CME295.

[00:01:51 - 00:02:01] And this is the second instance. So what can you expect from this class? So first of all,

[00:02:01 - 00:02:09] LLMs are basically everywhere now. And I guess our goal here is twofold. So the first one is

[00:02:10 - 00:02:16] to learn about the underlying mechanism that makes all this work. And we're going to see the

[00:02:16 - 00:02:23] transformer, which is the foundational architecture that makes all this work. And then the second

[00:02:23 - 00:02:32] thing is to know how these LLMs are trained and where they are applied. So in case you're still

[00:02:32 - 00:02:39] wondering if this class is good for you, I would say that this class is great for people who just

[00:02:39 - 00:02:45] in general have an interest in this field, either because you wanted to make it your

[00:02:46 - 00:02:52] career goal, if you want to be a research scientist or an ML scientist, or if you want to

[00:02:53 - 00:02:59] develop like a personal project that relies on LLMs to some extent, to just like knowing the

[00:02:59 - 00:03:05] caveats, I guess what works, what doesn't. Or just say if you're in a separate field

[00:03:05 - 00:03:12] and you just want to know how this whole AI, JNAI, LLMs thing works and how you can apply it to your

[00:03:12 - 00:03:22] domain. Okay, so now in terms of prerequisites, I would say that at a very minimum, you should have

[00:03:22 - 00:03:30] some foundations in ML, like basically know whether how a model is trained, what a neural network is,

[00:03:31 - 00:03:38] and also some basics in linear algebra, so basically how matrices are multiplied, for instance.

[00:03:39 - 00:03:46] But even if you have kind of a developing, I guess, competency in these fields, I guess it's fine,

[00:03:46 - 00:03:51] we still be here to help you out. I guess this is like the ideal set of prerequisites.

[00:03:52 - 00:04:02] Cool, so still on the logistics, so this class will be held every Friday from

[00:04:02 - 00:04:06] 3.30 to 5.20, and it will be held here.

[00:04:09 - 00:04:17] So this class is two units, and you have the choice to either take it as a letter or a credit, non-credits.

[00:04:18 - 00:04:22] So as you could tell from the setup, we're basically recording this class,

[00:04:23 - 00:04:29] and if you cannot, for some reason, attend this time, this slot, we'll make sure we're driven to

[00:04:31 - 00:04:36] make the recordings available either tonight, like every Friday night or on Saturday.

[00:04:38 - 00:04:46] So in terms of the grades, so what we're doing for this quarter is to have two exams,

[00:04:47 - 00:04:55] so one is the midterm, which will be happening during our fifth instance, which is October 24th.

[00:04:56 - 00:05:05] And then the second exam will be the final exam, which will be held in the week of December 8th,

[00:05:05 - 00:05:09] so the date is still TBD, so we'll let you know.

[00:05:10 - 00:05:20] Cool, so every time we have a lecture, we'll be posting the slides and the recordings on the website,

[00:05:21 - 00:05:26] and in case you're interested, we also have the syllabus in there, so you can know a little bit

[00:05:26 - 00:05:34] what are the topics that we'll be talking about, and the class textbook is the Super Study Guide,

[00:05:34 - 00:05:38] Transformer and LMS, so we have a copy here in case you want to take a look.

[00:05:39 - 00:05:44] So yeah, I guess a lot of the concepts that we have in this class will actually be in the book,

[00:05:44 - 00:05:47] so I guess it's a helpful way to follow this as well.

[00:05:50 - 00:05:56] And also we did some kind of very short condensed version of the school class that we called

[00:05:57 - 00:06:03] the VIP Cheat Sheets, so this one is available on GitHub in case you're interested, and yeah,

[00:06:04 - 00:06:06] also translated into a number of languages now.

[00:06:07 - 00:06:13] By the way, if your language is not there, let us know, and yeah, happy to work on that as well together.

[00:06:16 - 00:06:21] Okay, cool. I think it's the last things on the logistics part, so in terms of announcements,

[00:06:21 - 00:06:26] we'll be posting things on Canvas. In case you have any questions, you can of course reach out to us,

[00:06:27 - 00:06:33] but there is also a tab on Canvas that's called EDD, I'm sure you're familiar.

[00:06:34 - 00:06:38] So you just click on that, just post your question, and then Shervin and I will be responding.

[00:06:41 - 00:06:46] And yeah, I guess to reach out to us, you have this mailing list, or just like,

[00:06:46 - 00:06:48] you know, we're just two, so just fingers.

[00:06:51 - 00:06:56] Cool, so on the logistics, do we have any questions so far? And one thing I forgot to mention

[00:06:57 - 00:06:59] is that given that we're recording this class,

[00:07:00 - 00:07:07] I guess if you're asking a question, it may not be super clear for the viewer what your question was,

[00:07:08 - 00:07:13] so I'm going to make an effort to just repeat your question. It will sound weird, but yeah,

[00:07:13 - 00:07:19] try to not forget. But yeah, so yeah, any questions so far on the logistics?

[00:07:21 - 00:07:23] Yeah.

[00:07:23 - 00:07:33] So the question is whether they're like coding parts in the exams, so the answer is no.

[00:07:34 - 00:07:40] So the exams will purely focus on concepts that we see in class, and actually it's not meant to,

[00:07:40 - 00:07:45] you know, trap you. So I guess if you follow the class, if you know, you see the slides and like

[00:07:45 - 00:07:49] the concepts that we see should be fine. Yeah.

[00:07:53 - 00:07:59] Oh yeah, the question is if you're waitlisted, what do you do? I think, so by experience, you know,

[00:07:59 - 00:08:04] a lot of people will kind of finalize their schedule, some people will drop, some won't.

[00:08:04 - 00:08:08] In case you're still waitlisted, you know, come talk to us, but I'm pretty confident,

[00:08:08 - 00:08:11] you know, it's going to be okay because I think the waitlist right now is like six.

[00:08:12 - 00:08:16] So yeah, I think it should be fine. Cool. Yeah.

[00:08:17 - 00:08:24] They will be on the websites and we'll make sure to also post it in Canvas.

[00:08:25 - 00:08:29] Yeah. So the question was where the slides and they're on the websites.

[00:08:31 - 00:08:31] Cool. Yeah.

[00:08:31 - 00:08:37] Yeah.

[00:08:40 - 00:08:44] So question is on the waiting of the exams. So yeah, there is no homework.

[00:08:45 - 00:08:51] So 50% is midterm, 50% is final. And no grades, I mean, no waits are from that.

[00:08:52 - 00:08:56] And in particular, I mean, if this slide is conflicting with something,

[00:08:56 - 00:09:02] just keep in mind that we are recording this. So it's fine if you cannot attend the session.

[00:09:02 - 00:09:06] Yeah. Sorry.

[00:09:11 - 00:09:14] Oh, is the question that the final is about just a second half of the class?

[00:09:16 - 00:09:21] We have not written the exam yet, but I think this is something we're thinking of.

[00:09:21 - 00:09:24] So yeah, the final is probably going to be the second half,

[00:09:24 - 00:09:25] about the second half of the topics.

[00:09:29 - 00:09:37] Cool. Okay. Long story short, 50% midterm, 50% final exam. And yeah, it's a fun class.

[00:09:39 - 00:09:45] Cool. So with that, I'm going to just slowly start the class. So another thing that I want to

[00:09:45 - 00:09:51] mention was every time we're talking about something, you will see that at the bottom of the slide,

[00:09:51 - 00:09:57] there will be a source. It's mostly for, so first two credits, whatever we're voting, but also

[00:09:57 - 00:10:03] for you to kind of dig into those material a little bit more in case you're interested.

[00:10:04 - 00:10:09] Because of course, we have only like two hours per week and we're going to have nine or 10 weeks.

[00:10:09 - 00:10:14] So there's nowhere near the, you know, enough time for us to cover everything.

[00:10:15 - 00:10:21] And the second disclaimer is you will see that the fields is full of abbreviations.

[00:10:21 - 00:10:28] So I myself was completely scared of them when I started. But hopefully by the end of the class,

[00:10:28 - 00:10:32] you will have a mental mapping of what these abbreviations mean,

[00:10:32 - 00:10:37] respect to what they correspond to. So yeah, so if you have that mental mapping towards the end of

[00:10:37 - 00:10:46] the class, then we'll know we did a good job. So with that, let's start. And I guess we will start

[00:10:46 - 00:10:53] at the very high level because I would just assume that, I guess we're starting from scratch.

[00:10:54 - 00:11:02] And we're going to talk about NLP in general. So NLP is going to be our first abbreviation.

[00:11:02 - 00:11:09] So NLP stands for natural language processing. And it is a field that is around

[00:11:10 - 00:11:16] like manipulating text, just computing things with text. And at a very high level,

[00:11:17 - 00:11:24] can basically classify NLP tasks into three buckets. So the first bucket is what we call

[00:11:24 - 00:11:33] classification. So we have an input text as an input. And then what we want is to predict something.

[00:11:34 - 00:11:41] So one example is you have a movie review. And you want to predict whether the sentiment is

[00:11:41 - 00:11:48] positive, negative or neutral. So that's one example. You can also have intent detection,

[00:11:49 - 00:11:52] just knowing what for instance, the person want to do. So let's suppose you say,

[00:11:53 - 00:11:58] I want to create an alarm for tomorrow. So the intent here is create an alarm.

[00:11:59 - 00:12:04] So also to detect the language. So for instance, if you write in French, you want to detect that

[00:12:04 - 00:12:13] text is in French. Topic modeling. The second category is what we call multi classification.

[00:12:14 - 00:12:20] So we still have a text as input. But this time we predict more than one thing.

[00:12:21 - 00:12:27] So you have a number of tasks in that bucket as well. So one that is very popular is called

[00:12:27 - 00:12:37] named entity recognition, aka NER. So what that task does is given an input text, we want to

[00:12:37 - 00:12:43] basically label some specific words, like for instance, identifying whether something is a

[00:12:43 - 00:12:51] location or a time and so on. And then you have some other tasks as well that are a little bit

[00:12:51 - 00:12:57] more on the linguistic side. I think they're less trendy now, but I guess 10 years ago it was

[00:12:57 - 00:13:02] something that people would study a lot. So part of speech tagging, which is about just

[00:13:02 - 00:13:10] figuring out which word is a noun, a verb, etc. Or some parsing related tasks or dependency or

[00:13:10 - 00:13:19] constituency parsing. And then the last bucket, which is very popular these days, is the generation

[00:13:19 - 00:13:29] bucket. So you have the text as inputs, and you also have text as outputs. And here the length

[00:13:29 - 00:13:34] can be variable, meaning you don't know what the length of your output text will be beforehand.

[00:13:35 - 00:13:40] So here you have several tasks. So for instance, you have machine translation,

[00:13:40 - 00:13:46] so for instance something in English, and I wanted to let's say German. Question answering, so typically

[00:13:46 - 00:13:51] you know the chat GPT, Gemini that you're using, you know the assistance, so you ask a question and

[00:13:51 - 00:13:58] you have a response. And then you have like other tasks as well, like summarization, you want to

[00:13:58 - 00:14:05] summarize an article, let's say, or just generate something. So something can be generate codes,

[00:14:05 - 00:14:15] generate a poem, can also be a lot of things. Cool. So now what we will do is go through these tasks

[00:14:15 - 00:14:23] one by one to just illustrate what people typically handle with. So we're going to start with the first

[00:14:24 - 00:14:30] bucket, which is the classification bucket. And here we're going to illustrate this with the

[00:14:30 - 00:14:37] sentiment extraction task. So let's suppose we have a sentence, this teddy bear is so cute,

[00:14:37 - 00:14:44] we want our model to predict, you know, this to be a positive sentiment. But typically what you

[00:14:44 - 00:14:49] would use is, you know, data sets that are around sentiment extraction data sets. So I mentioned

[00:14:49 - 00:14:56] movie reviews, so this is IMDB critics, but you also have reviews about products, Amazon reviews,

[00:14:56 - 00:15:06] or, you know, tweets. Now I guess it's called X, so X posts. And the way you would evaluate such

[00:15:06 - 00:15:15] outputs would be by typically using traditional classification metrics. So you have accuracy,

[00:15:15 - 00:15:19] which is, you know, how many, what is the percentage of the observations that you correctly

[00:15:19 - 00:15:26] predicted? But you also have two key metrics, which I'm just going to remind, I'm not sure if

[00:15:26 - 00:15:33] everyone knows about them. So one is precision, which is out of all the positive predictions that

[00:15:33 - 00:15:42] you made, which ones were correct. And then the second one is recall. Out of all the true labels,

[00:15:43 - 00:15:49] how many of them did you correctly predict as being positive? And you have this metric called the

[00:15:49 - 00:15:56] F1 score, which basically takes the harmonic mean of precision and recall to just give you one number.

[00:15:57 - 00:16:03] So now you may wonder, you know, why do you need all these metrics? So the short answer is that

[00:16:03 - 00:16:11] sometimes you have tasks and data sets where your classes are very in balance. So for instance, you

[00:16:11 - 00:16:18] can have 99% of your data set that is positive label, and then only 1% of the data set, which is

[00:16:18 - 00:16:26] negative. And so here, if you take like a metric like accuracy, it can be very misleading. Because

[00:16:26 - 00:16:33] if you have a model that would predict everything as the majority class, then you would have a great

[00:16:33 - 00:16:38] classifier, but it's not the case. So that's why precision and recall really play a role.

[00:16:38 - 00:16:48] So that's what the first one. Okay, so now let's move to the second category of NLP tasks. So this

[00:16:48 - 00:16:55] one is the multi classification category. So you have an input text, and you predict multiple things.

[00:16:55 - 00:17:04] And we're illustrating this with the NER task, which as I mentioned, is about identifying the

[00:17:04 - 00:17:11] category of given words. And so here, for instance, we want to identify teddy bear as being an entity.

[00:17:13 - 00:17:21] I guess for that, you would use classification metrics, but not at the sentence level, but more

[00:17:21 - 00:17:28] either at the token level or at the entity type level. And by that, I mean, let's suppose you

[00:17:28 - 00:17:36] have a category, let's say location, and you want to know how well you're predicting words in that

[00:17:36 - 00:17:44] category. So you would typically aggregate these metrics as a function of that. Cool.

[00:17:47 - 00:17:52] Okay, let's go to the last category, which is, as I mentioned, the most popular one. So this one is

[00:17:53 - 00:18:01] text in, text out. So I'm illustrating this with the machine translation task, which is around

[00:18:02 - 00:18:08] translating a text from a source language to a target language. So here you have the example with

[00:18:08 - 00:18:16] English to French. So cute teddy bear is reading, nooghsant peluche mignon li. So for that, I guess

[00:18:16 - 00:18:25] it's harder to get data sets because here you need to have pairs of text. So you have a very popular

[00:18:25 - 00:18:32] data set that's called WMT, which stands for workshop on machine translation. And that one

[00:18:32 - 00:18:39] contains a bunch of paired sequences in different languages. So for instance, you have the English,

[00:18:39 - 00:18:44] French, English, German coming from the European Parliament data set, for instance.

[00:18:45 - 00:18:52] Okay, so to evaluate those, to evaluate the performance of your model, it's actually a lot more

[00:18:52 - 00:19:00] tricky because as you can imagine, you can have many different ways to translate something. I'm

[00:19:00 - 00:19:08] sure many of us in the room are bilingual, trial and trailing. So yeah, that's what is making this

[00:19:08 - 00:19:17] is making it this hard. So in the past, people have used several rule based metrics to do that.

[00:19:18 - 00:19:26] So one that you may have heard is blue. Blue stands for bilingual evaluation under study.

[00:19:27 - 00:19:35] And it is a measure of how well your translation stands with respect to a reference text.

[00:19:35 - 00:19:43] Same story for rouge, which is actually a suite of metrics, but captures that in a different way.

[00:19:44 - 00:19:49] And you will see that the machine learning community is funny because blue, I'm not sure if you know,

[00:19:49 - 00:19:58] French means blue, but rouge means red. So as they try to kind of add some fun in this.

[00:19:58 - 00:20:07] But the problem with these metrics is that you always need a reference text. So you basically

[00:20:07 - 00:20:17] need labels. And in practice, having labels is very cost expensive. It takes a lot of time,

[00:20:17 - 00:20:26] a lot of money to get labels. And we will see later in the class that with the progress that we have

[00:20:26 - 00:20:32] made in the LMS space or that the community has made in the LMS space, we can actually forego

[00:20:32 - 00:20:40] of this reference based metrics and go towards a more reference free kind of metrics. And we

[00:20:40 - 00:20:47] will see that later on. And then the last metric that I will say that people sometimes use is called

[00:20:47 - 00:20:53] perplexity. And perplexity only looks at the probabilities that are out to buy the model.

[00:20:54 - 00:21:00] And it basically quantifies how surprised the model is by its output.

[00:21:02 - 00:21:07] So blue and rouge, the higher the better, perplexity, the lower the better.

[00:21:10 - 00:21:21] And I guess LMS have been kind of a hot topic since 2022. But actually the field goes way back

[00:21:22 - 00:21:31] way before that year. So in the 80s, we'll see it in a second. But there's a class of models that

[00:21:31 - 00:21:39] were actually kind of third of even in the 80s. And the 90s, we had LSTMs that we'll see also in

[00:21:39 - 00:21:46] a second. But the problem was during that time, we didn't have the internet, we didn't have a lot

[00:21:46 - 00:21:51] of computers. And I guess this was one of the limiting factors which prevented these models from

[00:21:51 - 00:21:59] like the models from today from being trained. And then more recently, we've had several advances.

[00:21:59 - 00:22:09] So word to vex was really one of the kind of pioneering work in just computing meaningful

[00:22:09 - 00:22:15] embeddings. And we'll see it in a second. And then of course, we had the transformers, which were

[00:22:16 - 00:22:22] part of a paper that was published in 2017, which is basically at the foundation of the

[00:22:22 - 00:22:30] models that you see today. And then these models, they just were scaled up both by computers,

[00:22:31 - 00:22:37] but also in terms of like the data that was used to train them. And that's how LLMS were

[00:22:37 - 00:22:43] dubbed. And I guess these are more like the 2020s. But yeah, I guess we'll see those.

[00:22:46 - 00:22:58] Cool. Any questions on, I guess, the high level? Are there any good? Cool. So I guess

[00:23:00 - 00:23:06] the first question that I want to ask ourselves is what we want to do is to have a model that

[00:23:06 - 00:23:12] handles text. But models, they understand numbers. They don't really understand text.

[00:23:13 - 00:23:20] So we need to somehow do something with that text to make it more quantifiable,

[00:23:20 - 00:23:26] something that a model can understand. So if you look at a sentence, for instance,

[00:23:26 - 00:23:33] a cute teddy bear is reading, you first need to ask yourself, how can you cut

[00:23:34 - 00:23:43] this sentence to pass it to a model? So this part is called tokenization. And what it entails is

[00:23:44 - 00:23:50] basically cutting the text with respect to some arbitrary unit of text.

[00:23:52 - 00:23:58] So there are several ways of doing this. I guess the first way is doing it completely arbitrarily.

[00:23:58 - 00:24:02] So here, for instance, you would have A that would be one unit of text,

[00:24:03 - 00:24:08] cute would be another unit of text, teddy bear would be another one, and so on.

[00:24:09 - 00:24:15] And by the way, the unit of text is called a token, which is why the method is called tokenization.

[00:24:19 - 00:24:21] Another way would be to just separate by words.

[00:24:22 - 00:24:30] But I guess we would have, you know, always pros and cons. I guess one of the goals that we want to

[00:24:30 - 00:24:39] achieve is for us to then be able to represent these tokens in a meaningful way. So one con

[00:24:39 - 00:24:46] we're doing this at the word level is you will end up with words that look similar,

[00:24:47 - 00:24:53] but that are actually considered as different tokens. And I guess the limitation here is

[00:24:53 - 00:24:58] you will need to compute embeddings for these similar yet different tokens

[00:25:00 - 00:25:08] and somehow make their embedding similar. So I'll give you an example. So let's suppose I have the word

[00:25:08 - 00:25:16] bear and then you have another word plural form bears. So these two words, they are very

[00:25:16 - 00:25:22] similar. Just one is singular. The other one is plural. If we go ahead with the word level

[00:25:22 - 00:25:30] tokenization, then we will end up with just two different entities, which are basically,

[00:25:30 - 00:25:40] just considered as different. Same with run and then runs, you know, variations of verbs.

[00:25:42 - 00:25:53] So for that reason, people have dug into a category of tokenizers that are called subword

[00:25:53 - 00:26:02] tokenizers, which is around leveraging roots of words in order to find where the common

[00:26:02 - 00:26:07] roots that we can find is in these words. So for instance, for bear and bears, you would have

[00:26:07 - 00:26:16] the bear particle that would be kind of shared. And so I guess the pro is that you get to leverage

[00:26:17 - 00:26:26] the root of the words. But then the con here is that your sequence would be longer. And we will see

[00:26:26 - 00:26:35] why this is a con. It's later on, I guess I can give you a preview. So the complexity of these models

[00:26:36 - 00:26:43] is also a function of the sequence length. So the more tokens you have to process,

[00:26:44 - 00:26:50] the more time it would take for your model to run, because it needs to basically process all these

[00:26:50 - 00:27:00] tokens. So that's one con. So pro is it leverages the root of words. Con is it just makes your

[00:27:01 - 00:27:10] sequences longer. Okay, you have a last category of ways of tokenizing things, which is just going

[00:27:10 - 00:27:18] at the character level, just like taking all characters. So here, I guess you and I, when you

[00:27:18 - 00:27:28] write a message, we typically have sometimes misspellings. And with the subword way of tokenizing

[00:27:28 - 00:27:37] things, you may not be able to recognize the word that has been misspelled. And this is something

[00:27:37 - 00:27:44] that the character level tokenizer can, I guess, take into consideration. But here, the problem is

[00:27:44 - 00:27:50] you have a sequence length that's much, much longer, which will make your model, I guess,

[00:27:50 - 00:27:58] take much more time to process the sequence. So that's one con. And then the other con is, I guess,

[00:27:59 - 00:28:06] when you want to represent each of these tokens, I guess, it's very hard to know what a representation

[00:28:06 - 00:28:15] of a letter really means. Like, what does the representation of the letter you mean? Very hard.

[00:28:17 - 00:28:26] Cool. So I have just a quick recap. So word level is a super naive way, super simple way of,

[00:28:27 - 00:28:34] I guess, dividing your text into arbitrary units. But then the problem is, as we mentioned,

[00:28:34 - 00:28:40] we do not leverage the root of words. And I did not mention this, but there's a term.

[00:28:41 - 00:28:49] Whenever you cut something, and then at inference time, when you want to make a prediction,

[00:28:49 - 00:28:58] I guess one prerequisite that you have is that you need to have the token that you saw at training

[00:28:58 - 00:29:06] time. You need to have it in your training sets. And the problem is, let's suppose at inference time,

[00:29:06 - 00:29:11] you cut your text into words. And let's suppose you have not seen a word at training time,

[00:29:12 - 00:29:19] you will need to mark it as unknown. And so this thing is called OOV out of vocabulary.

[00:29:21 - 00:29:27] So luckily, the subword level tokenizer mitigates that problem. So you have

[00:29:28 - 00:29:35] like a lower risk of OOV, but still you can have. And as we mentioned in terms of the pro,

[00:29:36 - 00:29:46] you leverage the root of the words. And then character level is robust to our misspellings

[00:29:46 - 00:29:52] and our casing errors. But the problem is, it makes computations just much slower.

[00:29:52 - 00:30:01] And your sequences would be very, very long, which will also make your inference time much higher.

[00:30:03 - 00:30:08] That sounds good. I guess this is really the foundation of how to handle things with text.

[00:30:08 - 00:30:18] But yeah, doesn't make sense overall. Cool. Okay, so now, okay, what we did is we took

[00:30:19 - 00:30:25] an input text. What we did is we cut it into parts that are basically tokens.

[00:30:26 - 00:30:33] So in order for our model to understand these tokens, we need to find a representation for

[00:30:33 - 00:30:39] each of them. So here, we're going to take a look at this. So that's called the word representation,

[00:30:39 - 00:30:46] or more, I guess, in a more correct way, it should be token representation. So we want to find

[00:30:47 - 00:30:55] a way to represent each of these tokens. So the simple and naive way to do this would be

[00:30:55 - 00:31:05] to just assign a one hot vector for each word or for each token. So for instance, let's suppose we

[00:31:05 - 00:31:14] have a vocabulary of three tokens, book, soft, and teddy bears. We would have, let's say, soft,

[00:31:14 - 00:31:19] that is a one zero zero vector teddy bear that is, let's say, a zero one zero vector,

[00:31:20 - 00:31:27] and book that is, let's say, a zero zero one vector. So this is called one hot, including

[00:31:28 - 00:31:37] OHE, we typically see. So cool. Yeah, this is a way to represent our tokens. But

[00:31:37 - 00:31:45] basically what people want to do is compare these tokens to basically see which ones are more similar

[00:31:45 - 00:31:55] to what other ones. So common similarity measure that people use is something called cosine

[00:31:55 - 00:32:02] similarity. I'm not sure if you have heard of it. So you can think of it as just seeing what

[00:32:02 - 00:32:12] seeing what angle these vectors make in the n dimensional space. And if I guess they are

[00:32:12 - 00:32:17] pointing in the right in the same direction, then maybe they're similar, maybe if they're orthogonal,

[00:32:17 - 00:32:22] maybe they're kind of independent. And if they're completely opposite, then maybe they're opposite.

[00:32:22 - 00:32:29] That's basically the mental model we want to go into. So the problem is,

[00:32:29 - 00:32:37] if you represent your tokens in a one hot fashion, you will end up with all your vectors being

[00:32:37 - 00:32:47] orthogonal to one another. So that's the problem. So ideally what we want is for tokens that mean

[00:32:47 - 00:32:56] the same or similar to basically have a high similarity. And for tokens that are not similar,

[00:32:57 - 00:33:06] like about different things, to be more like orthogonal. So here, just for illustrative purposes,

[00:33:07 - 00:33:13] teddy bears are soft. So you want teddy bear and soft to be, I guess, with a high similarity.

[00:33:14 - 00:33:19] And let's say teddy bear and book, which is kind of independent, you want them to be closer to zero.

[00:33:20 - 00:33:25] So that's what you want. That's what you have with one hot encoding. And that's what you want.

[00:33:27 - 00:33:27] Yeah.

[00:33:31 - 00:33:32] Sorry.

[00:33:38 - 00:33:41] Oh, I see. The question is, why do you care about the norm?

[00:33:44 - 00:33:51] So I guess cosine similarity is actually normalized by norms. So it's

[00:33:52 - 00:33:56] dot products. Oh, you mean why did I just put dot products here instead of two?

[00:34:01 - 00:34:04] Oh, I see. And your question is, why do we not care about the norm?

[00:34:06 - 00:34:11] Cool. I guess the viewers know the question. I guess these measures, they're all, you know,

[00:34:11 - 00:34:18] measures. There are all ways to try to capture these kind of similarity things.

[00:34:19 - 00:34:27] So I guess, why do you not care about the norm? I guess it's how people have tried to kind of

[00:34:27 - 00:34:35] quantify that. I guess you will need to see how your vectors are trained and whether the norm

[00:34:35 - 00:34:42] would be indicative of something. I guess the best answer I can give you is, I guess this is a measure.

[00:34:42 - 00:34:49] This is not the perfect measure. Yeah. People may use also that product as a measure. But yeah,

[00:34:49 - 00:34:56] I don't have like a great answer for you. Cool. But as long as you capture, I guess, how these

[00:34:56 - 00:35:02] vectors, they're pointing, I guess typically what you care about is the angle between them.

[00:35:03 - 00:35:07] But yeah, typically you don't really take into consideration the norm.

[00:35:07 - 00:35:13] Cool. Any questions? Any other questions? Yep.

[00:35:21 - 00:35:22] Yep.

[00:35:27 - 00:35:27] Yep.

[00:35:29 - 00:35:29] Yep.

[00:35:38 - 00:35:44] It's a great question. So question is around size of vocabulary and how that would inform the

[00:35:44 - 00:35:49] choice respect to word, subword, and how that changes across languages. It's a great question.

[00:35:50 - 00:35:55] So I would say it really depends, first of all, on the tasks that you're trying to achieve. If your

[00:35:55 - 00:36:01] task is just about one language, you will just take that same language. You typically go with a

[00:36:01 - 00:36:09] subword tokenizer just because of the reasons that we mentioned here. So I guess subwords is

[00:36:09 - 00:36:17] a nice tradeoff between being able to identify words by their roots, like leveraging that,

[00:36:17 - 00:36:28] but also running less into the OOV risk. So in terms of the size, I know that people, they've,

[00:36:29 - 00:36:34] you know, like tried different things. I think typically for English, you would target something

[00:36:34 - 00:36:42] on the order of tens of thousands of vocabulary size. But you know, like nowadays, the models,

[00:36:43 - 00:36:48] they're a multilingual, they're also about codes. So you will see that the vocabulary size now is

[00:36:48 - 00:36:55] sometimes on the order of hundreds of thousands. Okay, so with respect to Chinese, so I guess you

[00:36:55 - 00:37:02] have this, you know, difference in characters that you're using. So for Latin, I guess it's the alphabet

[00:37:02 - 00:37:08] we're all accustomed to, but of course, for the other ones, you'd have something similar, but in,

[00:37:08 - 00:37:17] I guess, the target language character. So yeah, I would say order of magnitude, tens of thousands

[00:37:17 - 00:37:23] for one language, hundreds of thousands, if it's like multilingual. Yeah, these are the order of

[00:37:23 - 00:37:42] magnitude that you want to target for. Cool, yeah. Great question. So a question is how do you get

[00:37:42 - 00:37:46] those embeddings? So it's actually the next slide. So we're going to talk about this.

[00:37:46 - 00:38:00] Great. So, okay, so now that we know that the one hot encoding is not a good way to represent tokens,

[00:38:00 - 00:38:08] what we want to do is to learn those embeddings from the data. So I mentioned that there was this,

[00:38:09 - 00:38:14] you know, paper that came out in the 2010s, so I think it was 2013, that was called word to

[00:38:14 - 00:38:24] vex. And the reason why it was so popular is because they showed a very intuitive and interpretable

[00:38:24 - 00:38:30] way of seeing these embeddings, because they were saying something like, okay, king is the queen,

[00:38:30 - 00:38:35] what this is to that, like Paris is to France, what Berlin is to Germany. So there was basically a way

[00:38:35 - 00:38:41] to make sense of the embeddings. So now the question is how did they do that?

[00:38:41 - 00:38:50] So they had two ways of computing these embeddings. So one way was called continuous bag of words,

[00:38:50 - 00:38:58] the other one was called skipgram, but they all rely on the same idea, which is let's just leverage

[00:38:59 - 00:39:07] text that we have and then try to predict something that is part of the text based on,

[00:39:07 - 00:39:16] let's say, the context. So for instance, continuous bag of words, the goal is you take into consideration

[00:39:16 - 00:39:23] the words that are around a given target words, and your goal is to predict that target words.

[00:39:25 - 00:39:32] And skipgram is kind of the opposite, you go from a target word and you want to predict

[00:39:32 - 00:39:38] the words that are around it. So I guess this task is commonly called a proxy task,

[00:39:39 - 00:39:47] because at the end of the day, in this exercise, what we care about is not necessarily to predict

[00:39:47 - 00:39:54] the next word or at least not yet. Our goal is to learn a representation of these words that are

[00:39:54 - 00:40:04] meaningful. And so here, the idea is, if you have a model that somehow knows how to predict,

[00:40:04 - 00:40:13] let's say, the next word, then it means that your model has some understanding of how language works,

[00:40:15 - 00:40:21] which is basically what you want. You basically want an embedding that is reflective of,

[00:40:22 - 00:40:30] I guess, what language is, which is king and queen or similar, Paris and France,

[00:40:30 - 00:40:36] like this is the capital. You want to have these associations embedded in the representation.

[00:40:39 - 00:40:45] And let's go through a very simple example of what that looks like.

[00:40:45 - 00:40:54] So here, in our example, let's suppose that our proxy task is about predicting the next word.

[00:40:55 - 00:41:05] So here, what we take is a very vanilla neural network model, which basically receives a vector

[00:41:06 - 00:41:18] of size V, has some multiplication and a bias term to get like hidden states. And then another set

[00:41:18 - 00:41:27] of multiplications to get our final vector. So here, it's basically a very simple neural network.

[00:41:28 - 00:41:36] So the input is of size V. The hidden layer is of size D, which is typically much smaller than

[00:41:36 - 00:41:40] the vocabulary. So vocabulary is typically like tens of thousands or hundreds of thousands. So D is

[00:41:40 - 00:41:51] typically hundreds, like 768, for instance, is one example of dimension. So it's much, much smaller.

[00:41:52 - 00:41:59] So what we're trying to do is to learn the word representation through this proxy task.

[00:41:59 - 00:42:09] And what we're going to do is try to consider the words as inputs and predict the next word.

[00:42:12 - 00:42:19] So let's go with the first word of the sequence. So by the way, I use token and words interchangeably.

[00:42:21 - 00:42:27] So let's suppose we have the word A, and we want to predict the next word, which is the word Q.

[00:42:29 - 00:42:38] So what we do is we take the word A, we take the one hot encoding representation,

[00:42:40 - 00:42:45] and we pass it through the network. So here, if you're familiar with neural networks,

[00:42:45 - 00:42:51] so here you have, I guess, a multiplication between, I guess, a matrix and this vector.

[00:42:51 - 00:42:59] So you have a hidden state representation, which is a vector of size D. So here, let's suppose it's

[00:42:59 - 00:43:08] 0.2 and 0.9. So D equal 2. And then you have, I guess, another pass here. And then you get,

[00:43:08 - 00:43:16] after your softmax, a set of probabilities, which are around seeing what is the next word.

[00:43:17 - 00:43:27] So in this example, we have a vocabulary of size six. So the first word is predicted with probability

[00:43:27 - 00:43:34] 0.2, second word 0.4, and then the other words are all 0.1 in this example.

[00:43:36 - 00:43:45] So let's suppose that we want to somehow be able to maximize our prediction to be the second word

[00:43:45 - 00:43:55] of the vocabulary, which is the 0.4. So we basically compare the prediction with, I guess,

[00:43:55 - 00:43:59] 0100, which is the representation of the second word of the vocabulary.

[00:44:01 - 00:44:08] And then we do the backprop, we update the weights. I'm not sure if everyone is familiar with that

[00:44:08 - 00:44:16] part, but the idea here is once you obtain a prediction, you compute the loss, so typically

[00:44:16 - 00:44:26] cross entropy, which will determine how far off you are from the true answer. And based on that

[00:44:26 - 00:44:34] difference, you're going to update the weights in order to make your prediction closer to the truth.

[00:44:34 - 00:44:41] So that's what you do. And then you repeat that process and suppose you take the word cute,

[00:44:42 - 00:44:46] which as we said is the second word in the vocabulary. So the one hot

[00:44:47 - 00:44:58] encoding representation is 0100. So you go through that network, you have a hidden state,

[00:44:58 - 00:45:03] like the vector is 0.8 and 0.4, you do that again. And what you want to do is to predict

[00:45:03 - 00:45:10] the next token. And here's teddy bear. And so you see now your model in this example

[00:45:11 - 00:45:16] is predicting the next word to be kind of like uniform, but you want to somehow

[00:45:16 - 00:45:22] maximize the probability for teddy bear. So you go back doing this again and again for all the words.

[00:45:23 - 00:45:31] And at the end of the day, you obtain a model that learns how to predict the next words,

[00:45:32 - 00:45:38] which is basically the proxy task. And what you're going to do is to take the representation

[00:45:38 - 00:45:46] that the model learns, which is the green units. So what happens now is every time you have a word,

[00:45:47 - 00:45:55] you just represent that as one hot encoding representation. And you just multiply this

[00:45:56 - 00:46:05] with these weights and then you obtain the green representation. And that is your word representation.

[00:46:09 - 00:46:10] Does that make sense? Yeah.

[00:46:26 - 00:46:38] Yeah. Great question. Yes. Great question. So the question is about what does V correspond to

[00:46:38 - 00:46:43] and why there's only six? So yes, in this example, we only have six possible words,

[00:46:44 - 00:46:49] which is basically the vocabulary size, just like very kind of a two example, because in

[00:46:49 - 00:46:57] practice, there's many more. So I guess that's one of the challenges with language. So you can

[00:46:57 - 00:47:05] technically have many variations of words, which is why if you take a word level way to divide your

[00:47:05 - 00:47:11] text into tokens, you can end up with the vocabulary that's like very big because you need to account

[00:47:11 - 00:47:18] for all the variations of given words. And the other thing that I want to point out is

[00:47:20 - 00:47:24] let's suppose you have a vocabulary size of six, and it's the six words that you saw at training

[00:47:24 - 00:47:30] time. But what happens is if at inference time, you have a word that you have not seen at training

[00:47:30 - 00:47:39] time. And so the answer for that is typically what people do is they reserve a spot for what they

[00:47:39 - 00:47:50] call an unknown token or out of vocabulary token, which basically can think of it as a bucket for

[00:47:50 - 00:47:57] everything that we were not able to identify. So if let's suppose that inference time, you have

[00:47:58 - 00:48:03] a token that you were not able to identify, they will all take that representation, which is the

[00:48:03 - 00:48:13] unknown token representation. And it's by the way something that I guess the word level tokenizer

[00:48:13 - 00:48:19] has kind of trouble to do because you will have a much bigger chance of having out of vocabulary

[00:48:19 - 00:48:26] tokens. Subword level will have a lower chance. And then character level, I guess you don't have

[00:48:26 - 00:48:55] that problem. Does that answer your question? Yeah. Great question. So first question is

[00:48:55 - 00:49:01] when do you know when you're done? So the thing with the proxy task is when you train your model,

[00:49:02 - 00:49:07] I guess your true objective is to not really learn, I mean in this case, to learn how to predict the

[00:49:07 - 00:49:14] next word. Your objective is to have meaningful representations. But what you can do is to somehow

[00:49:14 - 00:49:21] track the loss function for the proxy test that you're pursuing, but then also taking into consideration

[00:49:21 - 00:49:29] that this is not necessarily your end goal. So I guess one very reasonable way of going about doing

[00:49:29 - 00:49:36] this is just to wait until your model converges. So here what you do is you track the loss as a

[00:49:36 - 00:49:42] function of, so there's this term epoch, just how many times your model sees the training set.

[00:49:42 - 00:49:48] And so you compare these different curves. And when this converges, this is typically like a

[00:49:48 - 00:49:55] good time to stop the training process and just see if that makes sense. Depends on your downstream

[00:49:55 - 00:50:01] task, of course. But that's one. Okay, so your second question, sorry, can you repeat the second

[00:50:01 - 00:50:22] question? Yeah. Yeah. Oh, great question. So the question is how do you know when the generation

[00:50:22 - 00:50:27] stops? I guess like otherwise it will stop, it will never stop. So yeah, exactly. So you have

[00:50:27 - 00:50:33] some spatial tokens. Typically you have end of sequence, end of sequence. So typically when you

[00:50:33 - 00:50:41] have the end of sequence token generated, then it's when it stops. All right. So second question was

[00:50:43 - 00:50:53] what informs the size of the hidden layer? I would say it's a trade off. Because you want

[00:50:53 - 00:50:59] the embedding to be rich enough that it can be informative for your downstream task. So for

[00:50:59 - 00:51:05] instance, if you want to somehow get an embedding of let's say your sentence, and if you want to,

[00:51:05 - 00:51:11] let's say, do a very, very specialist task, super, you know, like with a lot of different outcomes,

[00:51:11 - 00:51:17] maybe you want a vector that recaptures that. So maybe you want a bigger vector. But if you

[00:51:17 - 00:51:24] have like a very simple task, maybe a smaller vector, it makes sense. So I guess the size of your

[00:51:24 - 00:51:32] hidden dimension also impacts the complexity of whatever you're running after. Because of course,

[00:51:32 - 00:51:37] if you have longer vectors, you'll have more computations. So your inference would be probably

[00:51:37 - 00:51:44] more expensive, et cetera. So I guess there's a lot of factors. So just to recap, one is how

[00:51:44 - 00:51:51] complicated your downstream task is. Second one is how sensitive are you with like latency, cost,

[00:51:51 - 00:51:57] all these things. So it's really a trade off. But out there, you would typically see embeddings of

[00:51:57 - 00:52:04] who have hundreds or thousands. Of course, you know, these models, they've been growing. So

[00:52:05 - 00:52:08] number may change. But that's the order of magnitude that you're looking at.

[00:52:08 - 00:52:17] Right. This is indeed empirical. Yeah. I guess you can also rely on what others found

[00:52:17 - 00:52:23] and just go from that. Yeah, but 768 and yeah, like these numbers are things that people typically

[00:52:23 - 00:52:30] did. Yeah. Cool. Yeah.

[00:52:30 - 00:52:47] Yeah.

[00:52:47 - 00:52:54] Yeah. The question is how can you distinguish words that are spelled the same, but in different

[00:52:54 - 00:53:00] contexts. So you're way ahead of me. So this is basically the basics. And we're going to tackle

[00:53:01 - 00:53:07] methods that can tackle these problems of just contextualizing the word in the sentence.

[00:53:08 - 00:53:20] So yeah. So we'll see that in a bit. Cool. Not on time. So I'll try to get moving.

[00:53:21 - 00:53:29] So, okay. So now what we did was see how we could learn representations of tokens.

[00:53:31 - 00:53:39] But I guess you may also want to get representations of sentences or pieces of text.

[00:53:41 - 00:53:48] So one very naive way to do that with what we saw before is to take something like the average

[00:53:49 - 00:53:55] of words, let's say, the word representations. But the problem is you lose a lot of meaning,

[00:53:55 - 00:54:01] you lose the order, you lose, and I guess here, I think you pointed out very well,

[00:54:02 - 00:54:07] the representations that you learn are token specific regardless of where they're at.

[00:54:09 - 00:54:18] So that's why we have a class of models that aim at capturing the sequential nature of how

[00:54:18 - 00:54:25] text appears. So we're going to talk about RNNs, which stands for recurrent neural network.

[00:54:26 - 00:54:37] So what RNNs do is instead of processing words one at a time, what they do is they keep a hidden

[00:54:37 - 00:54:45] representation of the sentence so far, and they consider tokens one at a time.

[00:54:45 - 00:54:52] So as I mentioned before, this technique was actually you introduced like a fair amount of time

[00:54:52 - 00:55:01] ago, so in the 80s. And what this model does is it takes into consideration the order at which

[00:55:01 - 00:55:11] words appeared or tokens appeared. And so in this example, you start the, I guess, processing at

[00:55:11 - 00:55:18] the very beginning of the sentence, you have some dummy hidden states that is called A, typically

[00:55:18 - 00:55:24] noted A or H, it's called a hidden state activation or even sometimes a context vector.

[00:55:26 - 00:55:33] And you have some kind of a module that takes into account the hidden state so far,

[00:55:34 - 00:55:44] and the word at time step T. So here, time step one. So here, what it does is it takes in

[00:55:45 - 00:55:51] the meaning of the sentence so far and takes into consideration the words that is happening now.

[00:55:52 - 00:55:59] And it produces an output vector that here can be used to try to predict the next word. So for

[00:55:59 - 00:56:07] instance, here, we have this hidden state and this representation of the words that then you

[00:56:07 - 00:56:15] have some matrix multiplications in this blue box, and you have an output vector that you try to

[00:56:16 - 00:56:24] train on predicting the next words. And then you keep on doing that by

[00:56:25 - 00:56:34] keeping this hidden state, keeping track of this hidden state. And so you repeat the process.

[00:56:34 - 00:56:43] And I guess the way you would interpret this hidden state is it's a representation of the

[00:56:44 - 00:56:54] sequence process so far. So the good thing with RNNs is now the word order matters.

[00:56:56 - 00:57:02] And you're also able to encode the sentence in a more natural way.

[00:57:04 - 00:57:11] So let's see roughly how it works. So we have the same favorite example, so cute teddy bear is

[00:57:11 - 00:57:19] reading. So you would have the token A, you find the one including vector, you pass it through

[00:57:19 - 00:57:27] your network, you compute the hidden states, you try to predict cute. But then you keep track of

[00:57:27 - 00:57:36] the hidden states. And then you input that into another module. And then you also consider the

[00:57:36 - 00:57:42] next words. So you consider not only the word itself but also the hidden states of the sentence

[00:57:42 - 00:57:52] so far and you try to predict the next word again and again and again. So this is RNN.

[00:57:54 - 00:58:02] So RNNs were used for a bunch of tasks and just like mapping that to the categories that we saw

[00:58:02 - 00:58:11] before. For classification purposes, you can basically use the hidden states of the last

[00:58:12 - 00:58:18] word in your sentence. For instance, if you want to predict the review, like the sentiment of a

[00:58:18 - 00:58:25] review, you would take basically the last vector here and try to project it into the space of

[00:58:25 - 00:58:29] the predictions or the labels that you want to predict on. So for instance, if you want positive

[00:58:29 - 00:58:36] or negative, you can project that vector into that space. You can do that here. For multiclassification,

[00:58:36 - 00:58:42] so you would basically have the representation of the token of interest and you would project that.

[00:58:43 - 00:58:52] Or for generation, you would basically process the whole source text and then have

[00:58:53 - 00:59:01] kind of a context vector, a.k.a. activation vector, a.k.a. hidden states at the end of your processing

[00:59:02 - 00:59:07] which will then be used to decode the output prediction.

[00:59:09 - 00:59:16] This is how you would use an RNN for each of these tasks. So the reason why

[00:59:17 - 00:59:25] you have not really heard of RNNs these days is because they had some pros with a lot of cons.

[00:59:26 - 00:59:34] So one of the cons is that the meaning of the sentence is basically solely encapsulated into

[00:59:34 - 00:59:43] this hidden state. So you have this problem of long range dependencies which basically

[00:59:46 - 00:59:52] like impacts your ability to quote unquote remember what the models saw in the past.

[00:59:54 - 01:00:01] Which is why you have another class of models that try to build on RNNs. So this one is called LSTM's

[01:00:01 - 01:00:12] long short-term memory. And the goal of that extension is to have a way to somehow keep track

[01:00:13 - 01:00:19] of the things that are quote unquote important to remember on top of the hidden state that we

[01:00:19 - 01:00:28] talked about. So here you have A of t which is your activation. Like basically the sequence so far

[01:00:28 - 01:00:34] encoded in there and then you have another quantity that you track that is called the cell

[01:00:34 - 01:00:45] states. It's going to be noted C here. So this architecture aims at I guess improving that piece

[01:00:45 - 01:00:52] but I guess it was not perfect either. So yeah so that was like the main

[01:00:52 - 01:01:01] issue of RNN based methods which is that they have this issue of kind of forgetting what was in the

[01:01:01 - 01:01:07] past. So you will see in the literature that this phenomenon is called vanishing gradients.

[01:01:08 - 01:01:12] And the reason why it's called that way so I know we're kind of running out of time but I'm going to

[01:01:12 - 01:01:20] just explain that part. So in order for you to predict let's say the last words

[01:01:22 - 01:01:27] you're basically dependent on every hidden state that came before that.

[01:01:30 - 01:01:38] So far so good. And so whenever you want to update the weights of your model to match

[01:01:39 - 01:01:45] the prediction here with the actual prediction when you do the back propagation

[01:01:45 - 01:01:55] you somehow need to take into account that the loss the value here is basically not only a matter

[01:01:55 - 01:02:00] of this computation but also this computation or this computation that basically happens in a

[01:02:00 - 01:02:12] sequential matter. So you have this kind of this phenomenon of trying to I guess back propagate

[01:02:12 - 01:02:18] through time but the problem is in practice when you kind of write that down so it's a very ugly

[01:02:18 - 01:02:26] formula but when you write that down it ends up being a product of a bunch of quantities

[01:02:27 - 01:02:34] that can so if it's greater than one then it's exploding if it's less than one it's vanishing

[01:02:34 - 01:02:37] because if you multiply a lot of things that are less than one it just goes to zero.

[01:02:38 - 01:02:44] So I guess if you have something that you're trying to update that goes to zero you basically

[01:02:44 - 01:02:48] have trouble just like you know doing your updates. So that's a high level intuition.

[01:02:49 - 01:02:54] This is not the focus of this class which is why I'm not going to the detail of these ugly formulas

[01:02:54 - 01:03:01] but I hope you get the idea that for remembering things from the past it's not doing a great job

[01:03:01 - 01:03:11] because of this sequential I guess characteristic. Does that make sense?

[01:03:13 - 01:03:19] Okay I hope the next thing will make it more sense but before that I'll just recap what we saw.

[01:03:19 - 01:03:29] So our goal is to represent text. So we first started with representing words or tokens

[01:03:29 - 01:03:36] which was what we tried to do with word2vec and we saw that you know it was a good way to leverage

[01:03:36 - 01:03:43] you know proxy tasks to learn this representation but we had a bunch of limitations and one of

[01:03:43 - 01:03:49] them that you mentioned was that this was not aware of the context and also the word order didn't count

[01:03:51 - 01:04:00] and so you have this other class of methods that is able to take into consideration the words

[01:04:01 - 01:04:07] but then they have some trouble keeping track of things when the sequence gets very long

[01:04:07 - 01:04:13] and you have this problem of vanishing gradients or long range dependencies so whenever you see

[01:04:13 - 01:04:19] these terms it's basically referring to that and also another thing that I have not mentioned but

[01:04:19 - 01:04:25] the computations are very slow so when you want to train these models at training time

[01:04:26 - 01:04:33] in order to predict this word you basically need to compute all the seed and state before

[01:04:33 - 01:04:41] so when your sequence gets very long it just takes a very long time

[01:04:46 - 01:04:54] so for all of these reasons for I guess all these reasons so for the fact that

[01:04:55 - 01:05:05] the model has trouble remembering things from the past people have tried having more direct

[01:05:05 - 01:05:12] connections between something and the thing from the past and this is the idea behind attention

[01:05:14 - 01:05:22] so what attention does is it tries to have a direct link between what we're trying to predict

[01:05:23 - 01:05:32] and something from the past so in this example let's suppose I'm trying to translate an English

[01:05:32 - 01:05:39] sentence into a French one so here I guess the input sentence is given I'm you know computing

[01:05:39 - 01:05:44] the hidden states you know I'm processing words one at a time this is my traditional RNN so AQ

[01:05:44 - 01:05:51] Teddy Bear is reading so here I have a hidden state that I'm then decoding and you can imagine that

[01:05:53 - 01:06:02] when wanting to generate the next word of my translation it would be great if I knew

[01:06:04 - 01:06:11] what word I'm trying to predict or in other words it would be great if I could take a pick at

[01:06:12 - 01:06:19] a certain area of the input text so the idea behind attention is to have a direct link

[01:06:20 - 01:06:28] between what you're trying to predict and things before this is the idea behind attention

[01:06:29 - 01:06:37] and so it was introduced in 2014 and yeah again this is trying to kind of solve for this long

[01:06:37 - 01:06:47] ranch dependencies issues and so yeah this example we want to do that and this concept is going to

[01:06:47 - 01:06:55] actually be key for this class because we're going to see that the attention mechanism is

[01:06:56 - 01:06:59] the thing that is going to make everything I mean most of the things work

[01:07:02 - 01:07:07] and this is actually the main principle that the transformer paper relies on

[01:07:08 - 01:07:13] so the transformer which is the core architecture that we will see in this class

[01:07:14 - 01:07:21] has been introduced like or was introduced in 2017 in this paper named attention is all you need

[01:07:22 - 01:07:27] so even from the title you can see that you know the authors wanted to just rely on that on that part

[01:07:28 - 01:07:37] so what the authors tried to do was to move away from these sequential way of processing the text

[01:07:38 - 01:07:46] and instead let the model just have direct connections with all parts of the text at once

[01:07:49 - 01:07:55] so that is called self-attention so they tried that on translation tasks and they just

[01:07:55 - 01:08:03] realized that you know it was giving great results so back to the example that we're still using

[01:08:03 - 01:08:10] acute teddy bear is reading here what we would say is that in order to compute

[01:08:11 - 01:08:19] the representation of the token teddy bear we're going to look at all the other tokens

[01:08:19 - 01:08:29] in the sequence at once and directly with direct links so I guess back to your question

[01:08:29 - 01:08:35] here we would have a representation of teddy bear that would be unique to the context that it is

[01:08:35 - 01:08:42] part of so back to your question about riverbank and rubbing a bank like here the bank would have

[01:08:43 - 01:08:51] different representations so this is the idea I guess does the idea roughly make sense

[01:08:52 - 01:08:58] and again this is called the self-attention mechanism

[01:08:59 - 01:09:01] but how am I doing on time?

[01:09:05 - 01:09:11] cool so okay so this is the idea so now I'm going to just introduce another

[01:09:12 - 01:09:16] set of ideas which is more terminology but it's going to be very important

[01:09:16 - 01:09:24] so when you want to express something in terms of something else we use the words

[01:09:25 - 01:09:35] key sorry query key and value q k and v so in this example our goal is to figure out

[01:09:37 - 01:09:45] what other tokens is the query teddy bear more similar to so here the question is okay you have

[01:09:45 - 01:09:54] a query and you want to see what other tokens are most similar and so what you're going to do is

[01:09:55 - 01:10:03] to look at all the other tokens which are basically composed of keys and values so we're

[01:10:03 - 01:10:11] going to compare the query to the key to quantify how similar your query is to the given key

[01:10:11 - 01:10:19] and take the corresponding value so we'll see that in this example so let's suppose you want to

[01:10:19 - 01:10:23] express teddy bear as in terms of everything else what you're going to do is you're going to take

[01:10:23 - 01:10:32] the query teddy bear and you're going to compare that query with all the other keys to see which

[01:10:32 - 01:10:39] element is more similar and then weight the more similar ones and take their associated value

[01:10:41 - 01:10:49] so that's a very high level idea of how these things are of course we're going to see

[01:10:49 - 01:10:51] exactly how they work but that's a general idea

[01:10:55 - 01:11:02] okay cool and speaking of query and key and value we will also see that one benefit of

[01:11:02 - 01:11:11] expressing things this way is that we can express doing this self-attention competition

[01:11:11 - 01:11:21] across the whole sequence in a matrix format and GPUs love matrices so it's really like made for

[01:11:21 - 01:11:28] the hardware that we have and I guess what I mentioned here can be expressed in a form of

[01:11:28 - 01:11:38] softmax of the query and the key which is basically a way to get some kinds of weights of

[01:11:38 - 01:11:43] which values will be more important so for instance if a value is more important you'll have

[01:11:43 - 01:11:47] bigger weights and another one less important you'll have a smaller weight and you basically

[01:11:48 - 01:11:55] multiply that by the value so don't worry we'll have a detailed example after so if it still

[01:11:56 - 01:12:03] feels very you know high level fuzzy don't worry we'll have a detailed walkthrough

[01:12:05 - 01:12:09] and yes so this is how it works okay cool

[01:12:11 - 01:12:17] any questions on how self or what self-attention is yeah

[01:12:26 - 01:12:27] okay

[01:12:41 - 01:12:45] great great question so the question is what is value what is key I guess how do you get those

[01:12:45 - 01:12:50] what do they mean so first of all I just want to say that these quantities they're learned

[01:12:51 - 01:12:57] so you are not fixing them but from an interpretation standpoint you can interpret that the key

[01:12:58 - 01:13:06] is there for you to figure out which one is most similar to the query and the value is the actual

[01:13:06 - 01:13:13] value that is associated with that with that element so here you will have something like

[01:13:14 - 01:13:20] you want to express this in terms of all the values so the weights in your weighted average will be

[01:13:21 - 01:13:26] basically the dot product between basically between the query and the key and the value

[01:13:26 - 01:13:33] will be the actual vector that you will use but again these things are learned and there's

[01:13:33 - 01:13:38] something I've not mentioned but you mentioned it correctly so we're going to actually do projections

[01:13:39 - 01:13:43] to obtain these quantities and these projections are actually learned by the model

[01:13:47 - 01:13:59] sounds good okay cool so with that we have 15 minutes right to talk about the architecture

[01:13:59 - 01:14:02] um okay so

[01:14:05 - 01:14:13] at a very high level in order to make the self-attention mechanism happen the authors

[01:14:13 - 01:14:20] propose an architecture that is composed of two parts an encoder which is on the left side

[01:14:21 - 01:14:23] and a decoder which is on the right side

[01:14:23 - 01:14:32] so the application that they have is translation so what we'll go through the encoder is

[01:14:34 - 01:14:40] the input text in your source language and what is going to go through the decoder is the target

[01:14:40 - 01:14:50] language that you're predicting so the high level idea is you're going to compute meaningful

[01:14:50 - 01:14:55] embeddings from your input text by passing them through the encoder

[01:14:57 - 01:15:04] and you want that self-attention mechanism to apply meaning you want to compute representations of

[01:15:04 - 01:15:13] each token as a function of others and you do that by using a layer called the attention layer

[01:15:13 - 01:15:19] so multi-head attention layer but multi-head is just doing this computation you know in

[01:15:19 - 01:15:24] different ways to just allow the model to learn different representations or different projections

[01:15:25 - 01:15:36] but the idea here is you are going to input your input text and all the tokens in your input text

[01:15:37 - 01:15:43] are going to attend to one another so for instance acute teddy bear is reading you are going to

[01:15:43 - 01:15:51] compute the representation of all the tokens in this text basically as a function of others

[01:15:52 - 01:15:56] and you're going to do that with the encoder so here with the multi-head attention

[01:15:57 - 01:16:04] and then you have a feed forward layer which is just to kind of let the model learn another kind

[01:16:04 - 01:16:13] of projection and what you're going to obtain at the end of your encoding process is rich

[01:16:13 - 01:16:22] representations of the tokens from the input sentence the varsity goods but now your goal

[01:16:22 - 01:16:31] is to actually translate the input sentence so what you're going to do is to start your translation

[01:16:32 - 01:16:36] with let's suppose the beginning of sentence token it's your first token

[01:16:37 - 01:16:44] and what you're going to do is use all the representations from your input sentence

[01:16:45 - 01:16:53] in order to figure out what to predict next so this what I just said is the cross

[01:16:54 - 01:16:59] cross attention layer which is the one that is the second store this one

[01:17:01 - 01:17:06] which basically you know you see I'm not sure if you see the arrows but there are two arrows

[01:17:06 - 01:17:12] coming from the encoder one arrow coming from the decoder can anyone tell me what the error from

[01:17:12 - 01:17:15] the decoder stand like represents is it where are the key or value

[01:17:16 - 01:17:20] okay

[01:17:22 - 01:17:27] because there is one over three thirty three percent chance

[01:17:27 - 01:17:31] who wants to try is the key okay

[01:17:33 - 01:17:41] hmm query okay so the way to think about it is you're trying to ask yourself

[01:17:42 - 01:17:52] what are the words from the input that matter right so basically you want to know given your query

[01:17:53 - 01:18:00] what are the elements from the input that matter so here this arrow is indeed the query

[01:18:00 - 01:18:07] because this is the thing that you want to figure out and the keys and values are actually coming

[01:18:07 - 01:18:11] from the encoder which are basically coming from the input sequence

[01:18:14 - 01:18:19] and then you have another attention layer which is this one and that one is trying to

[01:18:22 - 01:18:30] figure out what other tokens of the output sentence that you're decoding is going to be useful to

[01:18:30 - 01:18:35] predict the next token so let's suppose you you know start decoding and you say

[01:18:37 - 01:18:43] an ursant polish which is in french to predict the next word you want to basically figure out

[01:18:44 - 01:18:51] where the tokens translated so far they are going to be useful to predict the next word so this

[01:18:51 - 01:19:00] is what this attention layer is about and it's called masked because it only looks at the tokens

[01:19:00 - 01:19:07] translated so far it does not look at tokens that were not translated because of course they were

[01:19:07 - 01:19:12] not translated so there's no way like on the right side of the of the token that you're trying to

[01:19:12 - 01:19:22] predict cool um so at a very high level you have this attention layer which is present in the

[01:19:22 - 01:19:30] encoder which is present in the decoder but it has several I guess use cases so the attention

[01:19:30 - 01:19:41] layer here aims at computing embeddings from the input sentence as a function of themselves

[01:19:42 - 01:19:47] and then the ones from the decoder so the first one the masked self attention layer aims

[01:19:49 - 01:19:54] at expressing something as a function of everything that has been decoded so far

[01:19:55 - 01:20:01] and the second one the cross attention layer tries to express things as a function of what

[01:20:01 - 01:20:12] has been seen in the inputs so here given that you are having direct links to different tokens

[01:20:13 - 01:20:20] you don't have this sense of order right because in the RNN you are basically expressing things

[01:20:21 - 01:20:27] you know one at a time so you had some sense of the word order but here you don't have it

[01:20:27 - 01:20:36] because it's like a direct link which is why you have position encodings which are there to inform

[01:20:37 - 01:20:43] on the position of the word in the sequence so we're not going to dig into that today but I just

[01:20:43 - 01:20:50] want to call that out so at a very high level and we're going to see this in a detailed example

[01:20:51 - 01:20:58] what we do is in order to translate a sentence from source language to target language we're

[01:20:58 - 01:21:04] first going to tokenize the text so you know dividing into arbitrary units we're going to

[01:21:04 - 01:21:10] learn an embedding for these tokens so this is what the input embedding is about then we're going to

[01:21:11 - 01:21:16] to add some encoding with respect to the position we're not going to talk about it today

[01:21:16 - 01:21:26] but just go to notes and then we go through the encoder so the encoder tries to figure out how to

[01:21:26 - 01:21:33] express things as a function of other things from the inputs so it does that in the multi-head

[01:21:33 - 01:21:39] attention layer and then it goes to a feed for all neural network which is just a way to just project

[01:21:40 - 01:21:46] the vectors to just like have some more degrees of freedom to learn things

[01:21:48 - 01:21:53] and then once you have these representations from the inputs you're then going to start your translation

[01:21:56 - 01:22:02] so you start with the BOS token and what you're trying to do is figure out what the next word is

[01:22:03 - 01:22:09] so you're going to see okay what are the words that were translated so far that are useful for

[01:22:09 - 01:22:16] a translation so this is what the masked multi-head attention layer does and then you have another

[01:22:16 - 01:22:24] attention layer which is about expressing things as a function of what was in the inputs which is

[01:22:24 - 01:22:30] the cross attention layer over there and then you have a feed for a neural network to again give

[01:22:30 - 01:22:38] some more degrees of freedom and at the end of the day you have a vector that you then go through

[01:22:38 - 01:22:48] softmax and it just is a way for you to guess what is the next word so you have a vector of size

[01:22:48 - 01:22:55] vocabulary size and you're going to use these values to determine what is your next word

[01:22:56 - 01:23:02] easy right any questions on this

[01:23:04 - 01:23:06] yeah

[01:23:09 - 01:23:13] all right that's a great question the question is what does head mean

[01:23:15 - 01:23:22] so i guess i went too fast i kind of ignored that part but when you do the attention self-attention

[01:23:22 - 01:23:31] computation you basically make queries interact with keys and then take the corresponding value

[01:23:32 - 01:23:39] but nothing prevents you from doing that several times so the term head is given to

[01:23:40 - 01:23:47] the projection matrices that you use to obtain the query key and value and when you have several

[01:23:47 - 01:23:52] heads what you're doing is you're allowing your model to learn different projections

[01:23:55 - 01:24:00] so it's basically an additional degree of freedom for your model to learn different

[01:24:00 - 01:24:06] associations between your vectors so it's a great question so typically it will be noted

[01:24:07 - 01:24:12] lowercase h number of heads and this is what this corresponds to

[01:24:13 - 01:24:17] does that answer your question cool

[01:24:19 - 01:24:19] very cool

[01:24:24 - 01:24:25] okay we have a lot to discuss but

[01:24:28 - 01:24:32] here i had a slide actually for this so this is the multi heads that you are mentioning so

[01:24:32 - 01:24:38] we're basically running the self-attention computation several times in parallel again with

[01:24:38 - 01:24:44] different projection matrices that the model learns so in case you have a computer vision

[01:24:44 - 01:24:54] background it is similar to having multiple filters in your convolution so it's the same idea

[01:24:54 - 01:24:57] but i guess it's different here

[01:24:57 - 01:24:59] yeah

[01:25:06 - 01:25:12] great question so question is are the projections different so we're not typically not constraining

[01:25:12 - 01:25:19] things we're just letting the model learn but in practice it just tends to learn different ways of

[01:25:19 - 01:25:23] seeing the same thing so yeah typically there is no constraint of course you have

[01:25:24 - 01:25:29] papers that dig into you know how about if you change this but typically you don't have any

[01:25:33 - 01:25:34] question

[01:25:34 - 01:25:34] cool

[01:25:38 - 01:25:43] great okay i will just mention one trick another trick that transformer

[01:25:44 - 01:25:47] authors use so it's called label smoothing

[01:25:49 - 01:25:51] who has heard of label smoothing here

[01:25:51 - 01:26:02] okay so uh when you think here is in nlp when you want to predict what comes next

[01:26:03 - 01:26:09] there's speaking more than one way like when you say what a great day what a great

[01:26:10 - 01:26:16] lecture what a great book what a great there's always multiple uh choices like there's more than

[01:26:16 - 01:26:23] one way of filling that gap so labels smoothing is a technique that tries to intuitively address that

[01:26:25 - 01:26:31] and what it does is instead of saying predict this word a hundred percent is this one there's no other

[01:26:31 - 01:26:38] words what it does is it says okay predict this word but there's a chance it's not this word

[01:26:40 - 01:26:45] and in practice what it does is it takes the one hot encoding and instead of saying it's a

[01:26:45 - 01:26:52] one zero zero zero that you need to predict it says it's a actually one minus epsilon and then epsilon

[01:26:52 - 01:26:58] over v uh minus one i guess um is you're trying to predict

[01:27:00 - 01:27:10] so in practice it's a method that tends to make your model be more unsure like it would be less

[01:27:10 - 01:27:16] sure about this prediction because you always tell it okay uh try to predict this but actually

[01:27:16 - 01:27:23] it's possible it's not it's not the correct value but in practice the authors see that it tends to

[01:27:23 - 01:27:28] improve metrics like blue which is a kind of proxy metric for translation tasks

[01:27:31 - 01:27:36] so yeah i think this method is like pretty general for nlp so yeah it's a good good one to know

[01:27:36 - 01:27:44] and with that i think there's about 20 ish minutes left so sure min is going to

[01:27:45 - 01:27:51] walk you through an end-to-end example and with that view yep

[01:27:57 - 01:28:06] the loo oh you so i guess here we can think of this as um something i guess some quantity

[01:28:06 - 01:28:14] it's not defined so some quantity uh and uh yeah the delta is like the like one hot if you want

[01:28:14 - 01:28:22] yeah something like this yeah it can also be a constant yeah yeah

[01:28:22 - 01:28:39] uh so question is uh is there a uh relation with exploring exploits it's an interesting one

[01:28:39 - 01:28:44] um so why would softmask give it for free by the way

[01:28:45 - 01:28:56] right but i guess it was still so i guess at the end of the day what you're trying to do

[01:28:56 - 01:29:02] is to compare your prediction with respect to the label so i guess the question here is do you

[01:29:02 - 01:29:08] want to compare with one zero zero zero or do you want to compare with something that is not one

[01:29:08 - 01:29:11] zero zero so i guess the softmax does not allow you to do that

[01:29:14 - 01:29:17] exactly yes so i'm not sure if this was super clear but this is actually the label so

[01:29:18 - 01:29:24] what we're trying to predict is not one zero zero but we change the label in a way that makes the model

[01:29:25 - 01:29:33] uh i guess predict something as less sure i guess cool thanks and with that yeah sure

[01:29:33 - 01:29:39] okay great thank you i've seen and uh yes so we saw basically how the transformer worked

[01:29:39 - 01:29:44] and now we're going to piece it all together with one specific example

[01:29:45 - 01:29:51] um okay great so let's take our favorite example again so acute teddy bear is reading

[01:29:51 - 01:29:59] and then we go um like all together through each step so first we thought we start with tokenization

[01:30:00 - 01:30:08] um so as we said we we can use any arbitrary decomposition to decompose this into tokens

[01:30:10 - 01:30:16] and then as someone mentioned you know you need to have some way to indicate like the start

[01:30:16 - 01:30:22] and the end of a sequence so typically this is done with the b os and e os tokens so you add them

[01:30:22 - 01:30:33] okay so now let's focus on the composition of each token representation so you have its embedding

[01:30:33 - 01:30:39] that is learned and then as i've seen mentioned in order to have an idea of what is the position

[01:30:39 - 01:30:45] of the words or the token i should say as part of the sequence you have some added information

[01:30:45 - 01:30:53] on the position embedding and here the original paper uses the convention of some signs and

[01:30:53 - 01:30:59] cosines that it adds additively to the representation so it's like an element wise addition

[01:31:01 - 01:31:09] okay great so now you have the position aware embedding for your token and you repeat that

[01:31:09 - 01:31:16] for each of your tokens okay so now you can see all of these embeddings in the format of a matrix

[01:31:16 - 01:31:22] which is of size d model which is the size of your embeddings and then the other dimension is the

[01:31:22 - 01:31:33] length of the sequence um so typically n so on makes sense so far any questions on the inputs

[01:31:33 - 01:31:40] okay great so now we will send this representation through the encoder

[01:31:41 - 01:31:47] okay so as i've seen said you have this concept of self-attention and the way you perform self

[01:31:47 - 01:31:58] attention is that you take this input and project it on three spaces so you project it to the space

[01:31:58 - 01:32:05] wq you get queries you project the same embeddings in the space wk you get keys

[01:32:06 - 01:32:14] and you do the same for values you get your values and then wq wk and wv are learned by the model

[01:32:14 - 01:32:24] they're like basically projection matrices so far so good okay so now with all of that in mind

[01:32:24 - 01:32:29] you can apply the formula that i've seen mentioned that is the self-attention formula

[01:32:29 - 01:32:36] which is softmax of q k transpose over square root of dk times v which gives you

[01:32:37 - 01:32:39] another matrix out of all of this

[01:32:42 - 01:32:49] now let's pause for a second and look at how this computation is done in practice and you know what's

[01:32:49 - 01:32:57] every step means so let's look at q you know when you compute q you basically you project

[01:32:57 - 01:33:03] your embeddings into that space what do you obtain you obtain a matrix where each row

[01:33:04 - 01:33:12] represents a given query when you say k transpose it's basically the same kind of matrix but

[01:33:12 - 01:33:18] transposed where each column represents the key representation of each token

[01:33:18 - 01:33:27] so now let's mix them together with the matrix multiplication so when you multiply each of them

[01:33:28 - 01:33:34] you see that each row represents the projection of the query over each key

[01:33:36 - 01:33:44] such that when you take the like matrix multiplication and get the softmax of all of this

[01:33:44 - 01:33:51] you get a probability distribution of the projection of the query over keys for each query

[01:33:51 - 01:33:53] each line will have this

[01:33:55 - 01:34:00] and yeah i don't know if anyone asked the question regarding you know why do we scale by square root

[01:34:00 - 01:34:09] of dq dk so it could be dq as well because matrix multiplication like the dot product here enforces

[01:34:09 - 01:34:17] the fact that dq equals dk and basically what you see is that this dot product as the dimension of

[01:34:17 - 01:34:23] key and queries grows it will tend to grow as well so you want to normalize uh this dot product

[01:34:23 - 01:34:27] and this is why you divide by square root of of the dimension of of keys

[01:34:30 - 01:34:37] okay great and then now you have your softmax of all of this and then you multiply it with the matrix

[01:34:37 - 01:34:46] v and this is what i've seen explained as having the query projected on the space of keys

[01:34:47 - 01:34:53] and then multiplied by the corresponding value so the value is the representation of the corresponding

[01:34:53 - 01:35:00] key that we project on so you end up with the weight sum of values for each query

[01:35:03 - 01:35:06] okay great does that make sense so far

[01:35:07 - 01:35:19] okay awesome and someone asked you know what is the multi-head stuff so your rights it's not just

[01:35:19 - 01:35:26] single one one time that it's done it's actually done each times and what you obtain is like all

[01:35:26 - 01:35:34] of that is done in parallel and at the end you obtain each such matrices and you concatenate

[01:35:34 - 01:35:40] them with respect to the columns and at the end of this you have another projection matrix that you

[01:35:40 - 01:35:50] call w o that will project all of these back to the original dimension of embeddings so it's a way

[01:35:50 - 01:35:58] for a network to basically have a dimension invariance way to bless you to go from uh like the

[01:35:58 - 01:36:00] the original dimension back to the original one

[01:36:03 - 01:36:05] any questions yep

[01:36:15 - 01:36:21] so the question is regarding age is it possible to get the same result each time and if you

[01:36:21 - 01:36:25] concatenate the same same thing you know will it be helpful did i get the question right

[01:36:25 - 01:36:33] so what makes it different so it's the magic of gradient descent so the network has an objective

[01:36:33 - 01:36:39] function at the end it has degrees of freedom its incentive is to build the representation

[01:36:39 - 01:36:44] that will be helpful to learn the next work so it doesn't have an incentive to copy the same thing

[01:36:44 - 01:36:51] or do the same mechanism and this is why in practice you see the model converge towards

[01:36:51 - 01:36:56] building different representations that it can then concatenate and then project into something

[01:36:56 - 01:37:02] useful so what what makes it such that you don't have the same thing nothing like you don't have

[01:37:02 - 01:37:09] any constraints but the nature of the learning that you let the model have makes it do so in practice

[01:37:14 - 01:37:15] any other questions

[01:37:16 - 01:37:23] yeah and another that is a great question i mean it's um like typically yeah gradient descent does wonders

[01:37:25 - 01:37:32] okay great so now that we have gone through the self-attention layer um you have another

[01:37:33 - 01:37:38] component that is the ffm and i think there was a question just here regarding how to choose the

[01:37:38 - 01:37:43] dimension of the hidden layer with respect to the input and outputs so when i've seen mentioned work

[01:37:43 - 01:37:50] to vex typically you have a smaller dimension than the input and outputs but here actually the

[01:37:50 - 01:37:57] hidden layer is of a bigger dimension than input and outputs and the rationale for that is that you

[01:37:57 - 01:38:03] want to have enough degrees of freedom for the model to learn useful representations so it's a

[01:38:03 - 01:38:13] way to complexify the features that you learn um and yeah just into okay great and you don't have

[01:38:13 - 01:38:20] just one encoder module you have actually n of them big n uh in the original paper and at the end of

[01:38:20 - 01:38:28] all of this you have an encoded uh context to where set of embeddings and then each of these

[01:38:29 - 01:38:36] set of encoded embeddings will be those that will be fed to the n decoders so you have like a stacked

[01:38:37 - 01:38:43] uh stacked uh succession of n encoders you have a stacked succession of n decoders

[01:38:43 - 01:38:50] and the last representation of the encoder is what we feed to the cross attention of each decoder

[01:38:54 - 01:39:01] so yeah we're going to see that more in detail so how do we even start the decoding process

[01:39:01 - 01:39:06] so you start with the b os token basically saying to the model you know hey we need to predict the

[01:39:06 - 01:39:14] next word uh you know let's start so what happens to the b os token at the very beginning so you

[01:39:14 - 01:39:20] feed it to the decoder and then similarly as before for an encoder you have a self-attention layer

[01:39:21 - 01:39:29] and as i've seen mentioned the self-attention layer um is causal so the attention will be done on the

[01:39:29 - 01:39:36] same token and the tokens that precede it so on on this first b os token you don't see a difference

[01:39:36 - 01:39:42] because it will just attend to itself but when you have uh like other tokens that you want to decode

[01:39:42 - 01:39:46] you will have this difference in where you attend with respect to the encoder

[01:39:48 - 01:39:56] okay great goes through the self-attention layer and then you have what i mentioned to be the um

[01:39:56 - 01:40:03] cross attention that takes as keys and values these encoded embeddings as inputs

[01:40:04 - 01:40:09] and then the queries are those of the that come out of the self-attention layer

[01:40:12 - 01:40:17] okay great and then once you do this cross attention you have just like in the encoder

[01:40:18 - 01:40:24] an ffm components that's uh main store representation breacher was there a question there

[01:40:24 - 01:40:26] no

[01:40:28 - 01:40:33] and then at the very end so you do that all of that end times and at the very end of the decoding

[01:40:33 - 01:40:41] process you have a linear projection and a softmax layer to turn the prediction of the next word

[01:40:41 - 01:40:48] into a probability distribution over the vocabulary okay great so we saw how to do that for the next

[01:40:48 - 01:40:56] word here and uh basically you do that again and again so you have found your next token

[01:40:57 - 01:41:04] and then uh which is like uh one hot one hot basically um encoding of what you want and then

[01:41:04 - 01:41:10] you take that embedding and then put it back in the decoder and continue this process and when do

[01:41:10 - 01:41:20] you stop it's a question for you all when you hit the eos token yeah yeah exactly

[01:41:23 - 01:41:29] okay great and with this process it's basically how the authors of this original

[01:41:30 - 01:41:35] like landmark paper did machine translation so this is typically the use case that was presented

[01:41:35 - 01:41:38] um yeah any questions

[01:41:45 - 01:41:52] okay awesome and with that thank you for your attention

