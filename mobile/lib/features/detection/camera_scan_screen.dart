import 'dart:io';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:image_picker/image_picker.dart';
import '../../core/theme/app_theme.dart';
import '../../providers/detection_provider.dart';
import 'detection_overlay_screen.dart';

class CameraScanScreen extends ConsumerStatefulWidget {
  const CameraScanScreen({super.key});

  @override
  ConsumerState<CameraScanScreen> createState() => _CameraScanScreenState();
}

class _CameraScanScreenState extends ConsumerState<CameraScanScreen> {
  File? _selectedImage;
  final ImagePicker _picker = ImagePicker();

  Future<void> _pickImage(ImageSource source) async {
    final XFile? picked = await _picker.pickImage(source: source, imageQuality: 85);
    if (picked != null) {
      setState(() {
        _selectedImage = File(picked.path);
      });
    }
  }

  Future<void> _processImage() async {
    if (_selectedImage == null) return;

    final success = await ref.read(detectionProvider.notifier).analyzeImage(_selectedImage!);
    if (success && mounted) {
      Navigator.pushReplacement(
        context,
        MaterialPageRoute(builder: (_) => const DetectionOverlayScreen()),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    final isAnalyzing = ref.watch(detectionProvider).isAnalyzing;

    return Scaffold(
      appBar: AppBar(
        title: const Text('AI Item Camera Scanner'),
      ),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          children: [
            Expanded(
              child: Container(
                width: double.infinity,
                decoration: BoxDecoration(
                  color: Colors.grey.shade200,
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: AppTheme.primary.withOpacity(0.3), width: 2),
                ),
                child: _selectedImage != null
                    ? ClipRRect(
                        borderRadius: BorderRadius.circular(18),
                        child: Image.file(_selectedImage!, fit: BoxFit.cover),
                      )
                    : Column(
                        mainAxisAlignment: MainAxisAlignment.center,
                        children: const [
                          Icon(Icons.center_focus_weak_rounded, size: 64, color: AppTheme.textSecondary),
                          SizedBox(height: 16),
                          Text(
                            'Point Camera at Donation Items',
                            style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: AppTheme.textSecondary),
                          ),
                          SizedBox(height: 4),
                          Text(
                            'AI will automatically detect & categorize items',
                            style: TextStyle(fontSize: 12, color: AppTheme.textSecondary),
                          ),
                        ],
                      ),
              ),
            ),
            const SizedBox(height: 20),

            if (isAnalyzing)
              Column(
                children: const [
                  CircularProgressIndicator(),
                  SizedBox(height: 12),
                  Text('Analyzing image with YOLO26s AI model...', style: TextStyle(fontWeight: FontWeight.bold)),
                ],
              )
            else
              Row(
                children: [
                  Expanded(
                    child: OutlinedButton.icon(
                      onPressed: () => _pickImage(ImageSource.gallery),
                      icon: const Icon(Icons.photo_library_rounded),
                      label: const Text('Gallery'),
                      style: OutlinedButton.styleFrom(padding: const EdgeInsets.symmetric(vertical: 14)),
                    ),
                  ),
                  const SizedBox(width: 12),
                  Expanded(
                    child: ElevatedButton.icon(
                      onPressed: _selectedImage == null
                          ? () => _pickImage(ImageSource.camera)
                          : _processImage,
                      icon: Icon(_selectedImage == null ? Icons.camera_alt_rounded : Icons.sparkles),
                      label: Text(_selectedImage == null ? 'Take Photo' : 'Analyze AI'),
                      style: ElevatedButton.styleFrom(padding: const EdgeInsets.symmetric(vertical: 14)),
                    ),
                  ),
                ],
              ),
          ],
        ),
      ),
    );
  }
}
