import 'package:flutter/material.dart';
import '../../core/theme/app_theme.dart';

class AIAssistantWidget extends StatelessWidget {
  final VoidCallback onScanPressed;

  const AIAssistantWidget({super.key, required onScanPressed}) : onScanPressed = onScanPressed;

  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        gradient: const LinearGradient(
          colors: [AppTheme.secondary, AppTheme.primary],
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
        ),
        borderRadius: BorderRadius.circular(20),
        boxShadow: [
          BoxShadow(
            color: AppTheme.primary.withOpacity(0.3),
            blurRadius: 12,
            offset: const Offset(0, 6),
          ),
        ],
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Container(
                padding: const EdgeInsets.all(8),
                decoration: BoxDecoration(
                  color: Colors.white.withOpacity(0.2),
                  shape: BoxShape.circle,
                ),
                child: const Icon(Icons.smart_toy_rounded, color: Colors.white, size: 24),
              ),
              const SizedBox(width: 12),
              const Text(
                'AI Assistant Guidance',
                style: TextStyle(
                  color: Colors.white,
                  fontSize: 18,
                  fontWeight: FontWeight.bold,
                ),
              ),
            ],
          ),
          const SizedBox(width: 0, height: 16),
          _buildFeatureRow(Icons.center_focus_strong, 'Scan Donation (Live YOLO26s AI Detection)'),
          const SizedBox(height: 8),
          _buildFeatureRow(Icons.category_rounded, 'View Detected Items (Auto Categories & Quantities)'),
          const SizedBox(height: 8),
          _buildFeatureRow(Icons.volunteer_activism, 'Find Best NGO (Semantic Embedding Match)'),
          const SizedBox(height: 8),
          _buildFeatureRow(Icons.local_shipping_rounded, 'Track Donation (Live Pickup Stepper)'),
          const SizedBox(height: 8),
          _buildFeatureRow(Icons.favorite_rounded, 'View Impact (Items & People Benefited)'),
          const SizedBox(height: 16),
          SizedBox(
            width: double.infinity,
            child: ElevatedButton.icon(
              onPressed: onScanPressed,
              icon: const Icon(Icons.camera_alt_rounded, color: AppTheme.primary),
              label: const Text(
                'Start AI Camera Scan',
                style: TextStyle(color: AppTheme.primary, fontWeight: FontWeight.bold),
              ),
              style: ElevatedButton.styleFrom(
                backgroundColor: Colors.white,
                padding: const EdgeInsets.symmetric(vertical: 14),
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildFeatureRow(IconData icon, String text) {
    return Row(
      children: [
        Icon(icon, color: Colors.white.withOpacity(0.9), size: 16),
        const SizedBox(width: 10),
        Expanded(
          child: Text(
            text,
            style: const TextStyle(color: Colors.white, fontSize: 13, fontWeight: FontWeight.w500),
          ),
        ),
      ],
    );
  }
}
