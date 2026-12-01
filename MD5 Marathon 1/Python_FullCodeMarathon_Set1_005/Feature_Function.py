VALID_CATEGORIES = ("ADAS", "Safety", "Comfort", "Infotainment")


def _is_positive_integer(value):
    return type(value) is int and value > 0


def _usage(feature):
    if isinstance(feature, dict):
        return feature.get("usage_count", feature.get("usage", 0))
    if isinstance(feature, (tuple, list)) and len(feature) >= 6:
        return feature[5]
    return 0


def _name(feature):
    if isinstance(feature, dict):
        return feature.get("feature_name", feature.get("name", ""))
    if isinstance(feature, (tuple, list)):
        return feature[1] if len(feature) > 1 else ""
    return ""


def _id(feature):
    if isinstance(feature, dict):
        return feature.get("feature_id", feature.get("id"))
    if isinstance(feature, (tuple, list)):
        return feature[0] if feature else None
    return None


def _model(feature):
    if isinstance(feature, dict):
        return feature.get("vehicle_model", feature.get("model", ""))
    if isinstance(feature, (tuple, list)):
        return feature[2] if len(feature) > 2 else ""
    return ""


def _category(feature):
    if isinstance(feature, dict):
        return feature.get("category", "")
    if isinstance(feature, (tuple, list)):
        return feature[3] if len(feature) > 3 else ""
    return ""


def validate_feature(feature):
    if not isinstance(feature, dict):
        return False

    required = ("feature_id", "feature_name", "vehicle_model",
                "category", "version", "usage_count")
    if not all(field in feature for field in required):
        return False
    if not isinstance(feature["feature_id"], int):
        return False
    if feature["category"] not in VALID_CATEGORIES:
        return False
    if not isinstance(feature["version"], str):
        return False
    if not feature["version"].startswith("V"):
        return False
    version_number = feature["version"][1:]
    if "." not in version_number:
        return False
    major_minor = version_number.split(".")
    if len(major_minor) != 2 or not all(part.isdigit() for part in major_minor):
        return False
    return _is_positive_integer(feature["usage_count"])


def add_feature(feature_list, feature=None, feature_name=None,
                vehicle_model=None, category=None, version=None,
                usage_count=None):
    if isinstance(feature, int) and feature_name is not None:
        feature = {
            "feature_id": feature,
            "feature_name": feature_name,
            "vehicle_model": vehicle_model,
            "category": category,
            "version": version,
            "usage_count": usage_count,
        }
    elif not isinstance(feature, dict) and isinstance(feature, (tuple, list)):
        feature = {
            "feature_id": feature[0],
            "feature_name": feature[1],
            "vehicle_model": feature[2],
            "category": feature[3],
            "version": feature[4],
            "usage_count": feature[5],
        }

    if len(feature_list) >= 20:
        return False
    if not validate_feature(feature):
        return False
    for existing in feature_list:
        if _id(existing) == feature["feature_id"]:
            return False
    feature_list.append(feature)
    return True


def update_feature_version(feature_list, feature_id, version):
    for feature in feature_list:
        if _id(feature) == feature_id:
            if isinstance(feature, dict):
                feature["version"] = version
            elif isinstance(feature, list) and len(feature) >= 5:
                feature[4] = version
            elif isinstance(feature, tuple) and len(feature) >= 5:
                index = feature_list.index(feature)
                feature_list[index] = feature[:4] + (version,) + feature[5:]
            return True
    return False


def display_features(feature_list):
    return list(feature_list)


def calculate_average_usage(feature_list):
    if not feature_list:
        return 0.0
    total = sum(_usage(feature) for feature in feature_list)
    return round(total / len(feature_list), 1)


def find_least_used_feature(feature_list):
    if not feature_list:
        return None
    least = min(feature_list, key=lambda feature: _usage(feature))
    return _name(least)


def find_features_by_category(feature_list, category):
    return [feature for feature in feature_list
            if _category(feature) == category]


def find_features_by_model(feature_list, vehicle_model):
    return [feature for feature in feature_list
            if _model(feature) == vehicle_model]


def count_features_per_model(feature_list):
    counts = {}
    for feature in feature_list:
        model = _model(feature)
        counts[model] = counts.get(model, 0) + 1
    return counts


def count_features_by_category(feature_list):
    counts = {}
    for feature in feature_list:
        category = _category(feature)
        counts[category] = counts.get(category, 0) + 1
    return counts


def generate_deployment_readiness_id(portfolio_id):
    return str(portfolio_id).upper() + "-READY"


def find_features_above_threshold(feature_list, threshold):
    return [feature for feature in feature_list
            if _usage(feature) > threshold]


count_features_per_category = count_features_by_category
