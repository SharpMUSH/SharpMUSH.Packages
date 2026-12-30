`+config calls/word=<word>` changes the word at the start of a call, `CALL` as shipped. Use what your setting has, such as `TEXT` or `COMLINK`.

Example:

`+config calls/word=COMLINK`

Output: the next call starts with COMLINK.

## What is kept

Calls are kept on a feed of the kind `call`, the newest 500 lines of each conversation. `@feed/set call/max_messages=100` keeps fewer, and `@feed/set call/max_age=30d` drops those older than 30 days. The people on a call can recall it, and staff who hold the `feed.admin` permission can read any of them. The help on `+call` tells players so.

**See also:** [[call|help:calls.call]] · [[config|help:plus-config.config]]
