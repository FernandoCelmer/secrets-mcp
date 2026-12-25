---
title: Your agent does not need to read your token
description: Why secrets-mcp injects secrets into commands instead of returning them.
date: 2026-12-25
category: Security
tags:
  - mcp
  - secrets
---

An agent that calls an API needs the call to be authenticated. It does not need the token in
its context. Those are different things, and most setups treat them as one.

`secrets-mcp` separates them. The model names the secret and the command. Your machine puts
the value in the environment of that one process, after you approve it, and removes it from
the output before the model reads it.

This stops the common accidents: tokens in chat history, in transcripts and in logs. It does
not stop an agent that has a free shell and decides to go around it. Use it with your
client's permission rules, and read the approval window.
