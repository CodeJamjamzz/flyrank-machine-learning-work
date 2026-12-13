"""Shared W05-compatible model contract for the W06 audit and W07 playbook."""
import hashlib
import runpy
import sys

import numpy as np
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

SEED = 42
NUMERIC = ['search_volume', 'competition', 'word_count', 'impressions_90d',
           'clicks_90d', 'sessions_90d', 'days_with_impressions',
           'content_age_days', 'days_since_last_update', 'ctr',
           'avg_position', 'engagement_rate', 'scroll_rate']
CATEGORICAL = ['content_type', 'main_intent']
REDUCED_NUMERIC = ['search_volume', 'competition', 'word_count',
                   'content_age_days', 'days_since_last_update']


def feature_frame(data, numeric, categorical):
    frame = data[numeric + categorical].copy()
    frame[numeric] = frame[numeric].replace([np.inf, -np.inf], np.nan)
    if 'avg_position' in numeric:
        frame['avg_position'] = frame.avg_position.mask(frame.avg_position <= 0)
    for col in set(numeric) & {'search_volume', 'word_count', 'impressions_90d',
                               'clicks_90d', 'sessions_90d'}:
        assert frame[col].dropna().ge(0).all()
        frame[col] = np.log1p(frame[col])
    return frame


def build_model(numeric, categorical):
    prepare = ColumnTransformer([
        ('numeric', Pipeline([
            ('impute', SimpleImputer(strategy='median', add_indicator=True)),
            ('scale', StandardScaler()),
        ]), numeric),
        ('category', Pipeline([
            ('impute', SimpleImputer(strategy='constant', fill_value='unknown')),
            ('encode', OneHotEncoder(handle_unknown='ignore')),
        ]), categorical),
    ])
    return Pipeline([('prepare', prepare), ('model', LogisticRegression(
        C=1.0, max_iter=3000, random_state=SEED))])


def grouped_split(root, data, target):
    sys.path.insert(0, str(root / 'scripts'))
    reference = runpy.run_path(str(root / 'scripts/03_train_model.py'))
    train, test, kind = reference['make_client_aware_split'](data, target)
    assert kind == 'client_holdout'
    assert set(data.client_id.iloc[train]).isdisjoint(data.client_id.iloc[test])
    return train, test


def split_digest(train, test):
    return hashlib.sha256(np.concatenate([train, [-1], test]).tobytes()).hexdigest()


def baseline_score(data):
    return (data.days_since_last_update.between(91, 180).astype(int)
            * data.impressions_90d.ge(300).astype(int) * data.impressions_90d).to_numpy()


def precision_at_k(labels, scores, k=50):
    assert len(labels) == len(scores) and len(labels) >= k
    order = np.argsort(-np.asarray(scores), kind='stable')[:k]
    return float(np.asarray(labels)[order].mean())


def ranking_metrics(labels, scores):
    assert np.isfinite(scores).all()
    return {'roc_auc': float(roc_auc_score(labels, scores)),
            'average_precision': float(average_precision_score(labels, scores)),
            'precision_at_50': precision_at_k(labels, scores),
            'base_rate': float(np.mean(labels))}
