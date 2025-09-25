import re
from urllib.parse import urlparse
import tldextract
import pandas as pd


def lexical_features(url):
    u = str(url).strip()
    if not u.startswith(("http://", "https://")):
        u = "http://" + u

    parsed = urlparse(u)
    netloc = parsed.netloc
    path = parsed.path or ""
    ext = tldextract.extract(netloc)

    features = {
        "url_len": len(u),
        "netloc_len": len(netloc),
        "path_len": len(path),
        "num_dots": u.count("."),
        "num_hyphen": u.count("-"),
        "num_qm": u.count("?"),
        "num_equal": u.count("="),
        "has_at": 1 if "@" in u else 0,
        "has_ip": 1 if re.match(r"^\d+\.\d+\.\d+\.\d+", netloc) else 0,
        "num_dirs": path.count("/"),
        "tld_len": len(ext.suffix or ""),
        "domain_len": len(ext.domain or ""),
    }
    return features


def build_lexical_df(urls):
    rows = [lexical_features(u) for u in urls]
    return pd.DataFrame(rows)


# ✅ This function is used inside train.py and app.py
# Joblib needs it to be importable when loading the model
def lexical_transform(x):
    return build_lexical_df(x).values
