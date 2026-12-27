# Module: Applied Cryptography (appliedcrypto)

This is a learning module on Applied Cryptography.  It's aim is to cover 
high-level cryptography --- mechanisms and their properties --- such that the 
students are aware of the possibilities and (if desired) can apply them when 
designing secure systems.

Each subdirectory has a README. For lectures, it contains a link to the video 
recording, a short summary, the intended learning outcomes and reading 
instructions. For assignments, it shortly describes the assignment. Apart from 
this README, there are the sources for the material.

The recommended order for the lectures:

  1. `modules/week-1/lecture-intro`
  2. `modules/week-1/lecture-ciphers`
  3. `modules/week-2/lecture-hash-functions`
  4. `modules/week-2/lecture-asymmetric-crypto`
  5. `modules/week-2/lecture-applied-hash`
  6. `modules/week-3/lecture-zk`
  7. `sidechannels`


## File Structure and Building

*To build* the PDFs, after cloning the repository you must clone its required 
submodules:
```shell
$ git submodule update --recursive --init
```
Then you can go into the directory of the desired document and run `make`.

The submodule `ta` is private, since it holds solutions. The command above skips 
it, and nothing here needs it: the instructions generated from it are committed. 


## Contributing

The module is part of the [Open Security Education][OpenSecEd] project and the 
maintainer is [Daniel Bosk][Maintainer].

[OpenSecEd]: https://github.com/OpenSecEd
[Maintainer]: https://github.com/dbosk

*To contribute*, please [fork the repository][ForkARepo], make your changes, 
commit them and then create a [pull request][PullRequest] in the original 
repository.

[ForkARepo]: https://help.github.com/articles/fork-a-repo/
[PullRequest]: https://help.github.com/articles/using-pull-requests/
