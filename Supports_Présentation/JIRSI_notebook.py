import marimo

__generated_with = "0.17.0"
app = marimo.App(width="medium")


@app.cell
def _(mo):
    mo.md(r"""# Import des outils""")
    return


@app.cell
def _():
    # Les outils d'affichage du notebook
    import marimo as mo
    # Le traitement des données
    import pandas as pd
    import numpy as np
    # L'affichage des graphiques
    import seaborn as sns
    import matplotlib.pyplot as plt
    import matplotlib
    # La gestion des fichiers du système
    import pathlib
    import os
    # Les packages de machine learning
    from sklearn.preprocessing import StandardScaler
    from sklearn.model_selection import train_test_split
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.metrics import accuracy_score, confusion_matrix
    from xgboost import XGBClassifier
    return (
        KNeighborsClassifier,
        RandomForestClassifier,
        StandardScaler,
        XGBClassifier,
        accuracy_score,
        confusion_matrix,
        matplotlib,
        mo,
        np,
        os,
        pd,
        plt,
        sns,
        train_test_split,
    )


@app.cell
def _(mo):
    mo.md(r"""# Import des Données""")
    return


@app.cell
def _(os):
    os.getcwd()
    return


@app.cell
def _(os, pd):
    # On suppose que le notebook marimo est lancé dans la racine du dossier JIRSI_2025_Initiation_ML. Sinon vous pouvez mettre directement son chemin d'accès entre guillemets dans la variable ci-dessous: data_location = "chemin/vers/le/fichier/data_triage_dataset.csv"
    data_location = os.path.join(os.getcwd(), "Données_Atelier", "data_triage_dataset.csv")

    raw_data = pd.read_csv(data_location, sep=";", encoding="iso_8859_9")
    return (raw_data,)


@app.cell
def _(raw_data):
    raw_data
    return


@app.cell
def _(mo):
    mo.md(r"""# Nettoyage du Tableau des Valeurs""")
    return


@app.cell
def _(raw_data):
    selected_data_train = raw_data.drop(columns=["Group", "Chief_complain", "KTAS_RN", "Diagnosis in ED", "Disposition", "KTAS_expert", "Error_group", "mistriage"])
    return (selected_data_train,)


@app.cell
def _(selected_data_train):
    selected_data_train
    return


@app.cell
def _(np, selected_data_train):
    selected_data_train["NRS_pain"] = selected_data_train["NRS_pain"].replace("#BOŞ!", np.nan).astype("Int64")
    selected_data_train["SBP"] = selected_data_train["SBP"].replace("??", np.nan).astype("Int64")
    selected_data_train["DBP"] = selected_data_train["DBP"].replace("??", np.nan).str.replace(".", "").astype("Int64")
    selected_data_train["HR"] = selected_data_train["HR"].replace("??", np.nan).astype("Int64")
    selected_data_train["RR"] = selected_data_train["RR"].replace("??", np.nan).astype("Int64")
    selected_data_train["BT"] = selected_data_train["BT"].replace("??", np.nan).astype("Float64")
    selected_data_train["Saturation"] = selected_data_train["Saturation"].replace("??", np.nan).astype("Int64")
    selected_data_train["KTAS duration_min"] = selected_data_train["KTAS duration_min"].str.replace(",",".").astype("Float64")
    return


@app.cell
def _(mo):
    mo.md(r"""# Exemple de traitement des colonnes catégoriques""")
    return


@app.cell
def _(selected_data_train):
    selected_data_train_with_cat = selected_data_train.copy(deep=True)
    selected_data_train_with_cat["Sex"] = selected_data_train_with_cat["Sex"].replace(1,"F").replace(2,"M")
    return (selected_data_train_with_cat,)


@app.cell
def _(selected_data_train_with_cat):
    selected_data_train_with_cat
    return


@app.cell
def _(pd, selected_data_train_with_cat):
    pd.get_dummies(selected_data_train_with_cat, columns=["Sex"], dtype="int64")
    return


@app.cell
def _(mo):
    mo.md(r"""# Remplissage des valeurs manquantes""")
    return


@app.cell
def _(selected_data_train):
    selected_data_train_filled = selected_data_train.transform(lambda x: x.fillna(x.mode()[0]))
    return (selected_data_train_filled,)


@app.cell
def _(selected_data_train_filled):
    selected_data_train_filled
    return


@app.cell
def _(mo):
    mo.md(r"""# Normalisation des valeurs""")
    return


@app.cell
def _(StandardScaler, selected_data_train_filled):
    scaler = StandardScaler()
    scaler.fit(selected_data_train_filled)
    selected_data_train_scaled = scaler.transform(selected_data_train_filled)
    return (selected_data_train_scaled,)


@app.cell
def _(pd, selected_data_train_filled, selected_data_train_scaled):
    pd.DataFrame(selected_data_train_scaled, columns=selected_data_train_filled.columns)
    return


@app.cell
def _(mo):
    mo.md(r"""# Séparation du jeu de données""")
    return


@app.cell
def _(raw_data, selected_data_train_scaled):
    X = selected_data_train_scaled
    y = raw_data["KTAS_expert"]
    return X, y


@app.cell
def _(X, train_test_split, y):
    X_temp, X_val, y_temp, y_val = train_test_split(X, y, test_size=0.2, stratify=y)
    X_train, X_test, y_train, y_test = train_test_split(X_temp, y_temp, test_size=0.15, stratify=y_temp)
    return X_test, X_train, X_val, y_test, y_train, y_val


@app.cell
def _(mo):
    mo.md(r"""# Entraînement des modèles""")
    return


@app.cell
def _(
    KNeighborsClassifier,
    RandomForestClassifier,
    XGBClassifier,
    X_train,
    y_train,
):
    knn_model = KNeighborsClassifier().fit(X_train, y_train)
    random_forest_model = RandomForestClassifier().fit(X_train, y_train)
    xgboost_model = XGBClassifier().fit(X_train, y_train - 1)
    return knn_model, random_forest_model, xgboost_model


@app.cell
def _(confusion_matrix, matplotlib, np, pd, plt, sns):
    import warnings

    def make_confusion_matrix_df (y_test,y_pred):
        confusion_matrix_df = pd.DataFrame(data=confusion_matrix(y_test,y_pred))
        confusion_matrix_df.index.rename("Actual",inplace=True)
        confusion_matrix_df.columns.rename("Predicted",inplace=True)
        return(confusion_matrix_df)

    def display_confusion_matrix (confusion_matrix_df):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            v_min = confusion_matrix_df.min(axis=None).min()
            v_max = confusion_matrix_df.max(axis=None).max()
            off_diagonal_mask = np.eye(*confusion_matrix_df.shape, dtype=bool)

            fig = plt.figure()
            gs0 = matplotlib.gridspec.GridSpec(1,2, width_ratios=[20,2], hspace=0.05)
            gs00 = matplotlib.gridspec.GridSpecFromSubplotSpec(1,2, subplot_spec=gs0[1], hspace=0)

            ax = fig.add_subplot(gs0[0])
            cax1 = fig.add_subplot(gs00[0])
            cax2 = fig.add_subplot(gs00[1])

            ax2 = sns.heatmap(confusion_matrix_df, annot=True, mask=~off_diagonal_mask, cmap=sns.color_palette("crest_r", as_cmap=True), vmin=v_min, vmax=v_max, fmt="d", ax=ax, cbar_ax=cax2, cbar_kws={'label': 'Number of Cases'})
            ax3 = sns.heatmap(confusion_matrix_df, annot=True, mask=off_diagonal_mask, cmap=sns.light_palette((0.9,0.3,0.1), input="rgb", as_cmap=True), vmin=v_min, vmax=v_max, ax=ax, cbar_ax=cax1, cbar_kws=dict(ticks=[]), fmt="d")

            ax3.set_xlabel("Predicted", weight="bold")
            ax3.set_ylabel("Actual", weight="bold")

            plt.show()
    return display_confusion_matrix, make_confusion_matrix_df


@app.cell
def _(mo):
    mo.md(r"""# Evaluation des Performances""")
    return


@app.cell
def _(X_val, accuracy_score, knn_model, y_val):
    y_pred_knn = knn_model.predict(X_val)
    knn_acc = accuracy_score(y_val, y_pred_knn)
    print(knn_acc)
    return (y_pred_knn,)


@app.cell
def _(display_confusion_matrix, make_confusion_matrix_df, y_pred_knn, y_val):
    display_confusion_matrix(make_confusion_matrix_df(y_val, y_pred_knn))
    return


@app.cell
def _(X_val, accuracy_score, random_forest_model, y_val):
    y_pred_rf = random_forest_model.predict(X_val)
    rf_acc = accuracy_score(y_val, y_pred_rf)
    print(rf_acc)
    return (y_pred_rf,)


@app.cell
def _(display_confusion_matrix, make_confusion_matrix_df, y_pred_rf, y_val):
    display_confusion_matrix(make_confusion_matrix_df(y_val, y_pred_rf))
    return


@app.cell
def _(X_val, accuracy_score, xgboost_model, y_val):
    y_pred_xgb = xgboost_model.predict(X_val)
    xgb_acc = accuracy_score(y_val - 1, y_pred_xgb - 1)
    print(xgb_acc)
    return (y_pred_xgb,)


@app.cell
def _(display_confusion_matrix, make_confusion_matrix_df, y_pred_xgb, y_val):
    display_confusion_matrix(make_confusion_matrix_df(y_val, y_pred_xgb))
    return


@app.cell
def _(
    KNeighborsClassifier,
    RandomForestClassifier,
    XGBClassifier,
    X_train,
    X_val,
    np,
    y_train,
    y_val,
):
    knn_model_augmented = KNeighborsClassifier().fit(np.concatenate((X_train, X_val), axis=0), np.concatenate((y_train, y_val), axis=0))
    random_forest_model_augmented = RandomForestClassifier().fit(np.concatenate((X_train, X_val), axis=0), np.concatenate((y_train, y_val), axis=0))
    xgboost_model_augmented = XGBClassifier().fit(np.concatenate((X_train, X_val), axis=0), np.concatenate((y_train, y_val)) - 1)
    return (xgboost_model_augmented,)


@app.cell
def _(X_test, accuracy_score, knn_model, y_test):
    y_pred_knn_augmented = knn_model.predict(X_test)
    knn_acc_augmented = accuracy_score(y_test, y_pred_knn_augmented)
    print(knn_acc_augmented)
    return (y_pred_knn_augmented,)


@app.cell
def _(
    display_confusion_matrix,
    make_confusion_matrix_df,
    y_pred_knn_augmented,
    y_test,
):
    display_confusion_matrix(make_confusion_matrix_df(y_test, y_pred_knn_augmented))
    return


@app.cell
def _(X_test, accuracy_score, random_forest_model, y_test):
    y_pred_rf_augmented = random_forest_model.predict(X_test)
    rf_acc_augmented = accuracy_score(y_test, y_pred_rf_augmented)
    print(rf_acc_augmented)
    return (y_pred_rf_augmented,)


@app.cell
def _(
    display_confusion_matrix,
    make_confusion_matrix_df,
    y_pred_rf_augmented,
    y_test,
):
    display_confusion_matrix(make_confusion_matrix_df(y_test, y_pred_rf_augmented))
    return


@app.cell
def _(X_test, accuracy_score, xgboost_model_augmented, y_test):
    y_pred_xgb_augmented = xgboost_model_augmented.predict(X_test)
    xgb_acc_augmented = accuracy_score(y_test - 1, y_pred_xgb_augmented - 1)
    print(xgb_acc_augmented)
    return (y_pred_xgb_augmented,)


@app.cell
def _(
    display_confusion_matrix,
    make_confusion_matrix_df,
    y_pred_xgb_augmented,
    y_test,
):
    display_confusion_matrix(make_confusion_matrix_df(y_test, y_pred_xgb_augmented))
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
