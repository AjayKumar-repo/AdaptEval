# -*- coding: utf-8 -*-
"""
Single entry point for loading tokenizers. Use this everywhere.

Why: under transformers 5.x, AlbertTokenizer ignores keep_accents=True and
applies NFKD + StripAccents, which deletes Tamil vowel signs and the pulli
("மார்பு வலி" -> "மரப வல"). Saving and reloading the tokenizer re-creates the
faulty normalizer, so it has to be replaced on every load.
The replacement matches the original SentencePiece model's output.
"""

from tokenizers import Regex, normalizers
from transformers import AutoTokenizer

_CHECK = "மார்பு வலி இல்லை"


def load_tokenizer(path_or_id, short_name, **kwargs):
    tok = AutoTokenizer.from_pretrained(str(path_or_id).replace("\\", "/"), **kwargs)
    if short_name == "indicbert":
        tok.backend_tokenizer.normalizer = normalizers.Sequence([
            normalizers.Replace("``", '"'),
            normalizers.Replace("''", '"'),
            normalizers.NFKC(),
            normalizers.Lowercase(),
            normalizers.Replace(Regex(" {2,}"), " "),
        ])
    # Guard: Tamil text must survive tokenization for every model.
    rebuilt = "".join(tok.tokenize(_CHECK)).replace("▁", "").replace("##", "")
    if rebuilt != _CHECK.replace(" ", ""):
        raise RuntimeError(f"{short_name}: tokenizer corrupts Tamil text ({rebuilt!r})")
    return tok
