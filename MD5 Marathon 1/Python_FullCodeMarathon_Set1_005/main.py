from Feature_Function import (
    add_feature,
    calculate_average_usage,
    count_features_by_category,
    count_features_per_model,
    display_features,
    find_features_by_category,
    find_features_by_model,
    find_least_used_feature,
    generate_deployment_readiness_id,
    update_feature_version,
)


features = []

while True:
    print("\n===== VEHICLE FEATURE MANAGEMENT =====")
    print("1. Add feature")
    print("2. Add invalid feature")
    print("3. Add duplicate feature")
    print("4. Display features")
    print("5. Update feature version")
    print("6. Calculate average usage count")
    print("7. Find features by vehicle model")
    print("8. Find features for an invalid model")
    print("9. Count features per model")
    print("10. Generate deployment readiness ID")
    print("11. Group features by category")
    print("0. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "0":
        print("Program terminates successfully.")
        break

    if choice in ("1", "2", "3"):
        try:
            feature_id = int(input("Feature ID: "))
            feature_name = input("Feature name: ").strip()
            vehicle_model = input("Vehicle model: ").strip()
            category = input("Category: ").strip()
            version = input("Version: ").strip()
            usage_count = int(input("Usage count: "))
        except ValueError:
            print("Invalid feature data.")
            continue

        feature = {
            "feature_id": feature_id,
            "feature_name": feature_name,
            "vehicle_model": vehicle_model,
            "category": category,
            "version": version,
            "usage_count": usage_count,
        }

        if add_feature(features, feature):
            print("Feature Added Successfully")
        elif any(_id == feature_id for _id in [f["feature_id"] for f in features]):
            print("Feature Already Exists")
        else:
            print("Invalid Feature Data")

    elif choice == "4":
        print(display_features(features))
    elif choice == "5":
        try:
            feature_id = int(input("Feature ID: "))
        except ValueError:
            print("Feature ID must be a whole number.")
            continue
        version = input("New version: ").strip()
        if update_feature_version(features, feature_id, version):
            print("Version Updated Successfully")
        else:
            print("Feature Not Found")
    elif choice == "6":
        print("Average Usage Count:", calculate_average_usage(features))
    elif choice == "7":
        model = input("Vehicle model: ").strip()
        result = find_features_by_model(features, model)
        if result:
            print([feature["feature_name"] for feature in result])
        else:
            print("Vehicle Model Not Found")
    elif choice == "8":
        model = input("Vehicle model: ").strip()
        result = find_features_by_model(features, model)
        print([feature["feature_name"] for feature in result]
              if result else "Vehicle Model Not Found")
    elif choice == "9":
        print(count_features_per_model(features))
    elif choice == "10":
        portfolio_id = input("Portfolio ID: ").strip()
        print(generate_deployment_readiness_id(portfolio_id))
    elif choice == "11":
        print(count_features_by_category(features))
    else:
        print("Invalid choice. Please try again.")
