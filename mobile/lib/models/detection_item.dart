class DetectionItem {
  final String itemName;
  final String category;
  final double confidence;
  int quantity;
  final bool donatable;
  String condition;

  DetectionItem({
    required this.itemName,
    required this.category,
    required this.confidence,
    required this.quantity,
    required this.donatable,
    this.condition = "Good",
  });

  factory DetectionItem.fromJson(Map<String, dynamic> json) {
    return DetectionItem(
      itemName: json['item_name'] ?? json['label'] ?? 'Unknown Item',
      category: json['category'] ?? 'Household',
      confidence: (json['confidence'] as num?)?.toDouble() ?? 0.85,
      quantity: (json['quantity'] as num?)?.toInt() ?? 1,
      donatable: json['donatable'] ?? true,
      condition: json['condition'] ?? "Good",
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'item_name': itemName,
      'category': category,
      'confidence': confidence,
      'quantity': quantity,
      'donatable': donatable,
      'condition': condition,
    };
  }
}
