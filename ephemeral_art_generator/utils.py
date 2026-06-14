import textwrap

def format_prompt(prompt):
    """Formats the generated prompt for better readability."""
    wrapper = textwrap.TextWrapper(width=80, initial_indent='  ', subsequent_indent='  ')
    return wrapper.fill(prompt)
