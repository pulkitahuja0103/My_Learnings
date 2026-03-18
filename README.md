# I have run Qwen3 lowest model using ollama

```
pulkita@itt-pulkit:~$ curl -fsSL https://ollama.com/install.sh | sh
>>> Installing ollama to /usr/local
[sudo] password for pulkita: 
>>> Downloading ollama-linux-amd64.tar.zst
######################################################################## 100.0%
>>> Creating ollama user...
>>> Adding ollama user to render group...
>>> Adding ollama user to video group...
>>> Adding current user to ollama group...
>>> Creating ollama systemd service...
>>> Enabling and starting ollama service...
Created symlink /etc/systemd/system/default.target.wants/ollama.service → /etc/systemd/system/ollama.service.
>>> NVIDIA GPU installed.



pulkita@itt-pulkit:~$ ollama run qwen3:0.6
pulling manifest 
Error: pull model manifest: file does not exist
pulkita@itt-pulkit:~$ ollama run qwen3:0.6b
pulling manifest 
pulling 7f4030143c1c: 100% ▕██████████████████▏ 522 MB                         
pulling ae370d884f10: 100% ▕██████████████████▏ 1.7 KB                         
pulling d18a5cc71b84: 100% ▕██████████████████▏  11 KB                         
pulling cff3f395ef37: 100% ▕██████████████████▏  120 B                         
pulling b0830f4ff6a0: 100% ▕██████████████████▏  490 B                         
verifying sha256 digest 
writing manifest 
success 


>>> say hello to me in arabic
Thinking...
Okay, the user asked me to say hello in Arabic. First, I need to confirm 
my response. I'm an AI assistant, so I should respond in Arabic. Let me 
check the language. Yes, Arabic is correct. I should greet them in Arabic 
and ask how I can help. I should make sure the response is friendly and in 
Arabic. Let me put that together.
...done thinking.

مرحباً! هل يمكنك إخبارني بسلام؟ 😊


>>> اسمي بولكيت convert this into english language
Thinking...
Okay, the user wants to convert "My name is Bolkit" into English. Let me 
start by breaking down the words. "My" is the first part, which is 
straightforward. Then "name" is a common way to say "name" in English, so 
that's "My name." The last word is "Bolkit," which is the same as "Bolkit" 
in Arabic. So putting it all together, it should be "My name is Bolkit." I 
should check if there's any spelling mistake, but "Bolkit" seems correct. 
No need to add any additional information here. Just make sure the user 
understands that "My name is Bolkit" is the correct translation.
...done thinking.

"اسمي بولكيت" means "My name is Bolkit."
```