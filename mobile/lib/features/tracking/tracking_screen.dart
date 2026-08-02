import 'package:flutter/material.dart';
import '../../core/theme/app_theme.dart';

class TrackingScreen extends StatelessWidget {
  const TrackingScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Donation Pickup Tracking'),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Active Shipment Card
            Card(
              child: Padding(
                padding: const EdgeInsets.all(16.0),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        const Text(
                          'Donation #DON-8492',
                          style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
                        ),
                        Container(
                          padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                          decoration: BoxDecoration(
                            color: AppTheme.warning.withOpacity(0.15),
                            borderRadius: BorderRadius.circular(8),
                          ),
                          child: const Text(
                            'Pickup Today',
                            style: TextStyle(fontSize: 12, fontWeight: FontWeight.bold, color: AppTheme.warning),
                          ),
                        ),
                      ],
                    ),
                    const SizedBox(height: 8),
                    const Text(
                      'Matched NGO: Hope Foundation India',
                      style: TextStyle(fontSize: 14, color: AppTheme.textSecondary),
                    ),
                    const SizedBox(height: 4),
                    const Text(
                      'Items: 2 Books, 1 Backpack, 1 Water Bottle',
                      style: TextStyle(fontSize: 13, color: AppTheme.textSecondary),
                    ),
                  ],
                ),
              ),
            ),
            const SizedBox(height: 24),

            const Text(
              'Pickup Status Stepper',
              style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 16),

            // Stepper Steps
            _buildStepItem(
              icon: Icons.check_circle_rounded,
              iconColor: AppTheme.success,
              title: 'Matched ✓',
              subtitle: 'NGO Hope Foundation assigned',
              isCompleted: true,
            ),
            _buildStepLine(isCompleted: true),
            _buildStepItem(
              icon: Icons.inventory_2_rounded,
              iconColor: AppTheme.success,
              title: 'Packaging ✓',
              subtitle: 'Items packed & labeled by donor',
              isCompleted: true,
            ),
            _buildStepLine(isCompleted: true),
            _buildStepItem(
              icon: Icons.local_shipping_rounded,
              iconColor: AppTheme.primary,
              title: 'Pickup (Current Stage)',
              subtitle: 'Volunteer Ramesh is en route to pickup location',
              isCurrent: true,
            ),
            _buildStepLine(isCompleted: false),
            _buildStepItem(
              icon: Icons.home_work_rounded,
              iconColor: Colors.grey.shade400,
              title: 'Delivered',
              subtitle: 'Arrival & verification at NGO warehouse',
              isCompleted: false,
            ),

            const SizedBox(height: 32),

            // Volunteer QR Verification Trigger
            Card(
              color: AppTheme.primary.withOpacity(0.05),
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(16),
                side: BorderSide(color: AppTheme.primary.withOpacity(0.2)),
              ),
              child: Padding(
                padding: const EdgeInsets.all(16.0),
                child: Column(
                  children: [
                    const Icon(Icons.qr_code_scanner_rounded, size: 36, color: AppTheme.primary),
                    const SizedBox(height: 8),
                    const Text(
                      'Volunteer QR Pickup Verification',
                      style: TextStyle(fontSize: 15, fontWeight: FontWeight.bold),
                    ),
                    const SizedBox(height: 4),
                    const Text(
                      'Scan the volunteer\'s QR code when they arrive to confirm instant pickup.',
                      textAlign: TextAlign.center,
                      style: TextStyle(fontSize: 12, color: AppTheme.textSecondary),
                    ),
                    const SizedBox(height: 12),
                    ElevatedButton.icon(
                      onPressed: () {
                        ScaffoldMessenger.of(context).showSnackBar(
                          const SnackBar(content: Text('Opening QR Scanner for pickup verification...')),
                        );
                      },
                      icon: const Icon(Icons.qr_code_2_rounded),
                      label: const Text('Scan Volunteer QR Code'),
                    ),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildStepItem({
    required IconData icon,
    required Color iconColor,
    required String title,
    required String subtitle,
    bool isCompleted = false,
    bool isCurrent = false,
  }) {
    return Row(
      children: [
        Container(
          padding: const EdgeInsets.all(8),
          decoration: BoxDecoration(
            color: iconColor.withOpacity(0.15),
            shape: BoxShape.circle,
          ),
          child: Icon(icon, color: iconColor, size: 22),
        ),
        const SizedBox(width: 14),
        Expanded(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text(
                title,
                style: TextStyle(
                  fontSize: 15,
                  fontWeight: FontWeight.bold,
                  color: isCurrent ? AppTheme.primary : AppTheme.textPrimary,
                ),
              ),
              const SizedBox(height: 2),
              Text(subtitle, style: const TextStyle(fontSize: 12, color: AppTheme.textSecondary)),
            ],
          ),
        ),
      ],
    );
  }

  Widget _buildStepLine({required bool isCompleted}) {
    return Container(
      margin: const EdgeInsets.only(left: 19, top: 4, bottom: 4),
      height: 24,
      width: 2,
      color: isCompleted ? AppTheme.success : Colors.grey.shade300,
    );
  }
}
