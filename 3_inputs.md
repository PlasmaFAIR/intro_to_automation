Removing hardcoded parameters
=============================

As it stands, our package can still be run as a script, but the
parameter values are still all hardcoded. In these exercises, we're
going to add the ability to set the parameters through command line
arguments and then with an input file.

Command line arguments
----------------------

The [`argparse`][argparse] module makes reading command line arguments
pretty straightforward. There are three steps to using it:

First, create an `ArgumentParser`:

```python
import argparse

parser = argparse.ArgumentParser(
    prog="ProgramName",
    description="What the program does",
    epilog="Text at the bottom of help",
)
```

Next, add arguments to the parser:

```python
parser.add_argument("filename", help="Help text")  # positional argument
parser.add_argument("-c", "--count")  # option that takes a value
parser.add_argument("-v", "--verbose", action="store_true")  # on/off flag
```

And then, finally, parse any command line arguments:

```python
args = parser.parse_args()
```

The above is sufficient to get a simple command-line program running:

```console
$ python3 example.py --help
usage: ProgramName [-h] [-c COUNT] [-v] filename

What the program does

positional arguments:
  filename              Help text

options:
  -h, --help            show this help message and exit
  -c COUNT, --count COUNT
  -v, --verbose

Text at the bottom of help
```

You can see that `argparse` automatically added a `--help` argument for us!

`args` is an [`argparse.Namespace`][namespace] object, and the
argument values can be accessed as a normal attribute:

```python
>>> args.count
"2"
```

There's a _lot_ of things you can do with `argparse`. For a more complete
walk-through, try the ["Python Module of the Week"
article][argparse_motw]. PyMotW is a fantastic resource for discovering and
learning how to use the very powerful Python standard library.

### Tasks

Don't forget to run the tests!

1. Create an `argparse.ArgumentParser` in your `main` function
2. Add arguments for `A`, `kappa`, `delta` and `R0`
   - Prefer using the keyword form `--argument-name` when your program
     takes multiple values, as multiple positional arguments are hard
     to read
   - The [`type`][argparse_type] argument to `add_argument` can be
     used to ensure the value is converted to the correct type
   - Make sure you add the `help` argument to each call
3. Parse the arguments and pass them through to `flux_surface`
4. Try running your program manually and playing with the inputs
5. We've still got a hardcoded filename -- let the user optionally set it
   through a `--output` argument, but have a sensible default.

**Bonus:**

- We always save the file and have to manually view it afterwards. Add a new
  argument to automatically display the plot before saving it. We want a flag
  that toggles on and off -- consult the `argparse` docs to see how to set the
  `action`.

**Advanced:**

- If you set a version for your package, add a `--version` argument
  with the `store_true` action. If this is set, print the version and
  `return`

Input files
-----------

Command line arguments are really great for quickly trying out
options, but it can be tricky to record what options were used for a
particular run. Instead, it's often much better to use input
files. These can be kept alongside the corresponding outputs, and
shared with others to enable them to reproduce and build on top of
your work.

There are many different file formats that you might consider when
choosing one for your input files. Some that you might consider:

- [JSON][json]: very popular, implementations in most programming languages,
  but lacks comments and can be difficult for humans to write
- [YAML][yaml]: also very popular with many implementations, but has several
  gotchas and is notoriously complex
- [INI][ini]: simple and flexible, with a loose syntax, with many different
  dialects or flavours
- [TOML][toml]: essentially INI with a formal syntax

We've briefly encountered TOML with our `pyproject.toml`, and from Python 3.11
it's available in the standard library as `tomllib`. It's usually a pretty
sensible first choice as a format for input files. Deeply nested structures are
a bit awkward, but otherwise it's general simple and easy enough for humans to
understand.

Using `tomllib` is pretty simple: `tomllib.load()` works with file handles
(as returned from `open` -- but note we need to open in `"rb"` mode)
and `tomllib.loads()` works with strings directly. Both of them return a
Python dict. The simplest way to read a file is like this:

```python
with open(filename, "rb") as f:
    data = tomllib.load(f)
```

### Tasks

1. Add a new argument `--filename` to your `parser`. You'll want to
   pass `default=None` to `add_argument` so that it has some default
   value. The [`argparse`][argparse_default] docs have some more
   information on this argument.
2. After parsing the command line arguments, if a filename has been
   passed, use `tomllib.load` to read the input file
3. Extract the Miller parameters from the data, use them instead of
   the other command line arguments

Here's an example input file that your program should be able to
handle:

```toml
# An example input file
[miller]
A = 2.2     # Aspect ratio
kappa = 3.0
delta = 0.7
R0 = 3.2
```

Loading this with `tomllib.load()` creates a `dict`:

```python
{
  "miller": {
    "A": 2.2,
    "kappa": 3.0,
    "delta": 0.7,
    "R0": 3.2,
  }
}
```

Note the nesting under `"miller"`.

**Bonus:**

- Try to avoid calling `flux_surface` in two different places. Code is
  often easier to maintain if you don't repeat yourself.
- Can you allow command line arguments to override values set in the
  input file?
- What the advantages and disadvantages of the input file nesting under
  "miller"?

**Advanced:**

- Consider using a data structure to hold the input parameters. What are the
  differences between using a `dict` and a `class`? How about a `dataclass`?
- Are there any advantages to using `pathlib.Path` as the `type` for our
  `filename` argument?

[argparse]: https://docs.python.org/3/library/argparse.html
[argparse_default]: https://docs.python.org/3/library/argparse.html#default
[argparse_type]: https://docs.python.org/3/library/argparse.html#type
[argparse_motw]: https://pymotw.com/3/argparse/index.html
[namespace]: https://docs.python.org/3/library/argparse.html#argparse.Namespace
[tomllib]: https://docs.python.org/3.11/library/tomllib.html
[json]: https://www.json.org/json-en.html
[yaml]: https://yaml.org
[ini]: https://en.wikipedia.org/wiki/INI_file
[toml]: https://toml.io/en/
