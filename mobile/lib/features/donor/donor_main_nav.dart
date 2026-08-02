import 'package:flutter/material.dart';
import '../../core/theme/app_theme.dart';
import 'donor_home_screen.dart';
import '../detection/camera_scan_screen.dart';
import '../tracking/tracking_screen.dart';
import '../profile/profile_screen.dart';

class DonorMainNav extends StatefulWidget {
  const DonorMainNav({super.key});

  @override
  State<DonorMainNav> createState() => _DonorMainNavState();
}

class _DonorMainNavState extends State<DonorMainNav> {
  int _selectedIndex = 0;

  void _onItemTapped(int index) {
    setState(() {
      _selectedIndex = index;
    });
  }

  @override
  Widget build(BuildContext context) {
    final List<Widget> pages = [
      DonorHomeScreen(onNavigateToTrack: () => setState(() => _selectedIndex = 3)),
      const Center(child: Text('NGO Matches Screen')),
      const CameraScanScreen(),
      const TrackingScreen(),
      const ProfileScreen(),
    ];

    return Scaffold(
      body: pages[_selectedIndex],
      floatingActionButton: FloatingActionButton(
        onPressed: () {
          Navigator.push(
            context,
            MaterialPageRoute(builder: (_) => const CameraScanScreen()),
          );
        },
        backgroundColor: AppTheme.primary,
        child: const Icon(Icons.camera_alt_rounded, color: Colors.white, size: 28),
      ),
      floatingActionButtonLocation: FloatingActionButtonLocation.centerDocked,
      bottomNavigationBar: BottomAppBar(
        shape: const CircularNotchedRectangle(),
        notchMargin: 8.0,
        child: Row(
          mainAxisAlignment: MainAxisAlignment.spaceAround,
          children: [
            IconButton(
              icon: Icon(Icons.home_rounded, color: _selectedIndex == 0 ? AppTheme.primary : AppTheme.textSecondary),
              onPressed: () => _onItemTapped(0),
              tooltip: 'Home',
            ),
            IconButton(
              icon: Icon(Icons.volunteer_activism, color: _selectedIndex == 1 ? AppTheme.primary : AppTheme.textSecondary),
              onPressed: () => _onItemTapped(1),
              tooltip: 'Matches',
            ),
            const SizedBox(width: 48), // Space for FloatingActionButton
            IconButton(
              icon: Icon(Icons.local_shipping_rounded, color: _selectedIndex == 3 ? AppTheme.primary : AppTheme.textSecondary),
              onPressed: () => _onItemTapped(3),
              tooltip: 'Track',
            ),
            IconButton(
              icon: Icon(Icons.person_rounded, color: _selectedIndex == 4 ? AppTheme.primary : AppTheme.textSecondary),
              onPressed: () => _onItemTapped(4),
              tooltip: 'Profile',
            ),
          ],
        ),
      ),
    );
  }
}
