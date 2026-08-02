import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import '../../core/theme/app_theme.dart';
import '../../providers/auth_provider.dart';
import 'ai_assistant_widget.dart';
import '../detection/camera_scan_screen.dart';

class DonorHomeScreen extends ConsumerWidget {
  final VoidCallback onNavigateToTrack;

  const DonorHomeScreen({super.key, required this.onNavigateToTrack});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final authState = ref.watch(authProvider);
    final userName = authState.user?.name ?? 'Donor';

    return Scaffold(
      appBar: AppBar(
        title: const Text('DonateAI Portal'),
        actions: [
          IconButton(
            icon: const Icon(Icons.notifications_none_rounded),
            onPressed: () {},
          ),
        ],
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Welcome Header
            Text(
              'Welcome back, $userName! 👋',
              style: const TextStyle(fontSize: 22, fontWeight: FontWeight.bold, color: AppTheme.textPrimary),
            ),
            const SizedBox(height: 4),
            const Text(
              'Scan unused items at home to match with local NGOs in need.',
              style: TextStyle(fontSize: 13, color: AppTheme.textSecondary),
            ),
            const SizedBox(height: 20),

            // AI Assistant Feature Card
            AIAssistantWidget(
              onScanPressed: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(builder: (_) => const CameraScanScreen()),
                );
              },
            ),
            const SizedBox(height: 24),

            // Impact Cards Row
            Row(
              children: [
                Expanded(
                  child: _buildStatCard('Total Items', '48 Items', Icons.inventory_2_rounded, AppTheme.primary),
                ),
                const SizedBox(width: 12),
                Expanded(
                  child: _buildStatCard('NGOs Helped', '6 NGOs', Icons.volunteer_activism, AppTheme.success),
                ),
              ],
            ),
            const SizedBox(height: 24),

            // Active Shipment Shortcut Card
            const Text(
              'Active Donation Pickup',
              style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 12),
            Card(
              child: ListTile(
                leading: Container(
                  padding: const EdgeInsets.all(10),
                  decoration: BoxDecoration(
                    color: AppTheme.warning.withOpacity(0.15),
                    shape: BoxShape.circle,
                  ),
                  child: const Icon(Icons.local_shipping_rounded, color: AppTheme.warning),
                ),
                title: const Text('Donation #DON-8492', style: TextStyle(fontWeight: FontWeight.bold)),
                subtitle: const Text('Status: En Route for Pickup • Today 2:00 PM'),
                trailing: const Icon(Icons.chevron_right_rounded),
                onTap: onNavigateToTrack,
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildStatCard(String title, String value, IconData icon, Color color) {
    return Card(
      child: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Icon(icon, color: color, size: 24),
            const SizedBox(height: 12),
            Text(value, style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: color)),
            const SizedBox(height: 2),
            Text(title, style: const TextStyle(fontSize: 12, color: AppTheme.textSecondary)),
          ],
        ),
      ),
    );
  }
}
