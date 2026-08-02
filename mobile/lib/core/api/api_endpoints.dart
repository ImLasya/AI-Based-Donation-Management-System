import 'dart:io';

class ApiEndpoints {
  // Configured for Android Emulator (10.0.2.2) and iOS/Web (localhost)
  static String get baseUrl {
    if (Platform.isAndroid) {
      return "http://10.0.2.2:8000/api";
    }
    return "http://localhost:8000/api";
  }

  // Auth
  static const String login = "/auth/login";
  static const String register = "/auth/register";
  static const String me = "/auth/me";

  // AI Detection
  static const String detect = "/detection/detect";

  // Donations
  static const String donations = "/donations";
  static const String donationList = "/donations/list";
  static const String donationMatches = "/donations/matches";
  static const String donorStats = "/donations/donor/stats";
  static const String impactAnalytics = "/donations/impact-analytics";

  // Demands
  static const String demands = "/donations/demands";
  static const String myDemands = "/donations/demands/my";

  // Admin
  static const String adminStats = "/donations/admin/stats";
}
