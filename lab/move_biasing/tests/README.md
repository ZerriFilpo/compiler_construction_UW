Move biasing application (var only)


## Default (no move biasing)
uv run compiler.py tests/fib.lfun > tests/fib_default.s

## Move biasing on
uv run compiler.py tests/fib.lfun --fmove-biasing > tests/fib_mvbi.s 

## Getting the diff
diff tests/fib_default.s tests/fib_mvbi.s 

## Results

32,34c32,33
<     movq %rbx, %rcx
<     subq $2, %rcx
<     movq %rcx, %rdi
---
>     subq $2, %rbx
>     movq %rbx, %rdi
37,39c36,37
<     movq %r12, %rdx
<     addq %rcx, %rdx
<     movq %rdx, %rax
---
>     addq %rcx, %r12
>     movq %r12, %rax
73,75c71,72
<     movq %rbx, %rdx
<     imulq %rcx, %rdx
<     movq %rdx, %rax
---
>     imulq %rcx, %rbx
>     movq %rbx, %rax

## Move biasing application complete

Example add from the lab

## Default (no move biasing)
uv run compiler.py tests/add.lfun > tests/add_d.s 

## Move biasing on
uv run compiler.py tests/add.lfun --fmove-biasing > tests/add_mv.s

## Getting the diff
diff tests/add_d.s tests/add_mv.s 

## Results

17,20c17,18
<     movq %rdi, %rcx
<     movq %rsi, %rdx
<     addq %rdx, %rcx
<     movq %rcx, %rax
---
>     addq %rsi, %rdi
>     movq %rdi, %rax