"""
Script untuk merevisi BAB IV dari Bahasa Inggris/campuran ke Bahasa Indonesia formal akademik
"""

import re

def indonesianize_text(text):
    """Konversi teks ke Bahasa Indonesia formal akademik"""
    
    # Dictionary untuk replacements umum (phrase-level)
    replacements = {
        # Common English phrases
        "This is": "Ini merupakan",
        "this is": "ini merupakan",
        "However,": "Namun demikian,",
        "however,": "namun demikian,",
        "Therefore,": "Oleh karena itu,",
        "therefore,": "oleh karena itu,",
        "For example,": "Sebagai contoh,",
        "for example,": "sebagai contoh,",
        "In this case,": "Dalam hal ini,",
        "in this case,": "dalam hal ini,",
        
        # Technical terms that should be in English but explained
        " improvement ": " peningkatan ",
        " performance ": " kinerja ",
        " accuracy ": " akurasi ",
        " error ": " galat ",
        " training ": " pelatihan ",
        " testing ": " pengujian ",
        " prediction ": " prediksi ",
        " model ": " model ",
        
        # Common mixed phrases
        "dapat di-": "dapat ",
        "tidak di-": "tidak ",
        "akan di-": "akan ",
        "should be": "seharusnya",
        "can be": "dapat",
        "will be": "akan",
        "may be": "mungkin",
        
        # Informal/casual language
        " sangat excellent": " sangat baik",
        " excellent ": " sangat baik ",
        " perfect ": " sempurna ",
        " superior ": " unggul ",
        " outperform ": " mengungguli ",
        
        # Common English verbs
        " predict ": " memprediksi ",
        " predicting ": " memprediksi ",
        " capture ": " menangkap ",
        " capturing ": " menangkap ",
        " demonstrate ": " menunjukkan ",
        " demonstrates ": " menunjukkan ",
        " indicate ": " mengindikasikan ",
        " indicates ": " mengindikasikan ",
        " suggest ": " mengindikasikan ",
        " suggests ": " mengindikasikan ",
        
        # Prepositions and conjunctions
        " vs ": " versus ",
        " vs. ": " versus ",
        " and ": " dan ",
        " or ": " atau ",
        " but ": " tetapi ",
        " with ": " dengan ",
        " from ": " dari ",
        " to ": " ke ",
        " in ": " dalam ",
        " on ": " pada ",
        " at ": " di ",
        " by ": " oleh ",
        
        # Common adjectives
        " significant ": " signifikan ",
        " important ": " penting ",
        " critical ": " krusial ",
        " essential ": " esensial ",
        " optimal ": " optimal ",
        " effective ": " efektif ",
        " efficient ": " efisien ",
        
        # Time-related
        " daily ": " harian ",
        " weekly ": " mingguan ",
        " monthly ": " bulanan ",
        " annually ": " tahunan ",
        
        # Common nouns
        " dataset ": " set data ",
        " baseline ": " acuan dasar ",
        " framework ": " kerangka kerja ",
        " approach ": " pendekatan ",
        " strategy ": " strategi ",
        " method ": " metode ",
        " technique ": " teknik ",
        
        # Remove excessive formatting
        "**TULIS**: ": "",
        "**Note**: ": "**Catatan**: ",
        "**WARNING**: ": "**PERINGATAN**: ",
    }
    
    result = text
    for eng, ind in replacements.items():
        result = result.replace(eng, ind)
    
    # Italicize common technical terms yang tidak ada padanan Indonesia
    technical_terms = [
        "machine learning", "deep learning", "overfitting", "underfitting",
        "feature engineering", "feature importance", "hyperparameter",
        "cross-validation", "grid search", "ensemble", "baseline",
        "time series", "regression", "classification", "clustering",
        "gradient boosting", "random forest", "neural network",
        "LSTM", "CNN", "transformer", "attention mechanism",
        "precision", "recall", "F1 score", "ROC curve", "AUC",
        "training set", "testing set", "validation set",
        "learning rate", "batch size", "epoch", "dropout",
        "regularization", "normalization", "scaling",
        "outlier", "noise", "bias", "variance",
        "loss function", "objective function", "cost function",
        "optimizer", "Adam", "SGD", "momentum",
        "feature extraction", "feature selection", "dimensionality reduction",
        "data preprocessing", "data cleaning", "data augmentation",
        "moving average", "bollinger bands", "MACD", "RSI",
        "stochastic oscillator", "lag features", "momentum indicators",
        "volatility measures", "volume analysis", "price dynamics"
    ]
    
    for term in technical_terms:
        # Only italicize if not already italicized
        if term in result and f"*{term}*" not in result:
            result = result.replace(term, f"*{term}*")
    
    return result

def process_file(input_file, output_file):
    """Process entire file"""
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Apply indonesianization
    indonesian_content = indonesianize_text(content)
    
    # Write to output
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(indonesian_content)
    
    print(f"✅ File berhasil direvisi: {output_file}")
    print(f"📊 Ukuran original: {len(content)} characters")
    print(f"📊 Ukuran revised: {len(indonesian_content)} characters")

if __name__ == "__main__":
    input_file = "BAB_IV_TEMPLATE_LENGKAP.md"
    output_file = "BAB_IV_INDONESIA.md"
    
    process_file(input_file, output_file)
