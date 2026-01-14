import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:path_provider/path_provider.dart';
import 'package:hive/hive.dart';
import 'app/app.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();

  // Initialize Hive for local storage
  final dir = await getApplicationDocumentsDirectory();
  Hive.init(dir.path);

  // Pre-open the counter box
  await Hive.openBox<dynamic>('counter_box');

  runApp(const ProviderScope(child: App()));
}
