class UserModel {
  final String id;
  final String email;
  final String name;
  final String role; // 'donor', 'ngo', 'admin'
  final String? phone;
  final String? city;
  final String? state;
  final String? orgName;

  UserModel({
    required this.id,
    required this.email,
    required this.name,
    required this.role,
    this.phone,
    this.city,
    this.state,
    this.orgName,
  });

  factory UserModel.fromJson(Map<String, dynamic> json) {
    return UserModel(
      id: json['id']?.toString() ?? '',
      email: json['email'] ?? '',
      name: json['name'] ?? json['contact_person'] ?? json['org_name'] ?? 'User',
      role: json['role'] ?? 'donor',
      phone: json['phone'],
      city: json['city'],
      state: json['state'],
      orgName: json['org_name'],
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'email': email,
      'name': name,
      'role': role,
      'phone': phone,
      'city': city,
      'state': state,
      'org_name': orgName,
    };
  }
}
