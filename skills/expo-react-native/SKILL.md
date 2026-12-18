---
name: expo-react-native
description: "Guides React Native development with Expo: project setup, Expo Router navigation, EAS Build and EAS Update (OTA), native modules with expo-modules-api, UI patterns, data storage, push notifications, authentication, and testing. Use when building or configuring Expo apps, EAS builds/updates, Expo Router, native modules, push notifications, or auth flows. For architecture decisions such as offline-first and state, use react-native-architecture."
---

# Expo + React Native

Production React Native development with Expo — routing, builds, OTA updates, and native modules.

## Contents

- When to Use / When NOT to Use — applicability
- Project Setup — creating a project and templates
- Expo Router — file-based routing, layouts, navigation
- EAS Build / EAS Update (OTA) — cloud and local builds, store submit, over-the-air updates, rollback
- Native Modules — expo-modules-api
- Common UI Patterns / Data Storage — UI recipes and persistence options
- Push Notifications / Authentication — setup and flows
- Testing — unit and component testing
- Common Mistakes / Quick Reference — pitfalls and command cheat sheet

## When to Use

- Starting a new React Native project with Expo
- Implementing file-based navigation with Expo Router
- Configuring EAS Build for cloud or local builds
- Setting up OTA updates with EAS Update
- Creating native modules with expo-modules-api
- Implementing push notifications
- Setting up authentication with expo-auth-session
- Writing tests for React Native with Jest or Detox

## When NOT to Use

- Pure native iOS development (use ios-developer)
- Web-only React app (use react-expert or frontend-pro)
- Flutter or other non-RN frameworks
- Expo SDK < 50 (patterns may differ for older versions)

## Project Setup

```bash
# Create new project
npx create-expo-app@latest my-app --template tabs

# Or with specific template
npx create-expo-app@latest my-app --template blank-typescript
```

### Directory Structure

```
app/                     # Expo Router (file-based routing)
  (tabs)/                # Tab group layout
    _layout.tsx
    index.tsx
    explore.tsx
  (auth)/                # Auth group (no tab bar)
    _layout.tsx
    login.tsx
    register.tsx
  _layout.tsx            # Root layout
  +not-found.tsx         # 404 page
components/              # Shared components
  ui/
    Button.tsx
    Input.tsx
hooks/                   # Custom hooks
  useAuth.ts
  useColorScheme.ts
lib/                     # Utilities and services
  api.ts
  storage.ts
constants/               # App constants
  Colors.ts
assets/                  # Images, fonts
```

## Expo Router

### Root Layout

```tsx
// app/_layout.tsx
import { Stack } from 'expo-router';
import { ThemeProvider } from '@react-navigation/native';
import { useFonts } from 'expo-font';
import * as SplashScreen from 'expo-splash-screen';
import { useEffect } from 'react';

SplashScreen.preventAutoHideAsync();

export default function RootLayout() {
  const [loaded] = useFonts({
    SpaceMono: require('../assets/fonts/SpaceMono-Regular.ttf'),
  });

  useEffect(() => {
    if (loaded) SplashScreen.hideAsync();
  }, [loaded]);

  if (!loaded) return null;

  return (
    <ThemeProvider value={colorScheme === 'dark' ? DarkTheme : DefaultTheme}>
      <Stack>
        <Stack.Screen name="(tabs)" options={{ headerShown: false }} />
        <Stack.Screen name="(auth)" options={{ headerShown: false }} />
        <Stack.Screen name="+not-found" />
      </Stack>
    </ThemeProvider>
  );
}
```

### Tab Layout

```tsx
// app/(tabs)/_layout.tsx
import { Tabs } from 'expo-router';
import { Ionicons } from '@expo/vector-icons';

export default function TabLayout() {
  return (
    <Tabs screenOptions={{
      tabBarActiveTintColor: '#007AFF',
      headerShown: true,
    }}>
      <Tabs.Screen
        name="index"
        options={{
          title: 'Home',
          tabBarIcon: ({ color, size }) => (
            <Ionicons name="home" color={color} size={size} />
          ),
        }}
      />
      <Tabs.Screen
        name="explore"
        options={{
          title: 'Explore',
          tabBarIcon: ({ color, size }) => (
            <Ionicons name="compass" color={color} size={size} />
          ),
        }}
      />
    </Tabs>
  );
}
```

### Navigation Patterns

```tsx
import { router, useLocalSearchParams, Link } from 'expo-router';

// Imperative navigation
router.push('/profile/123');
router.replace('/login');
router.back();

// With params
router.push({ pathname: '/product/[id]', params: { id: '42' } });

// Reading params
// app/product/[id].tsx
export default function ProductScreen() {
  const { id } = useLocalSearchParams<{ id: string }>();
  return <Text>Product {id}</Text>;
}

// Declarative navigation
<Link href="/settings">
  <Text>Settings</Text>
</Link>

// Protected routes pattern
// app/(auth)/_layout.tsx
import { Redirect } from 'expo-router';
import { useAuth } from '@/hooks/useAuth';

export default function AuthLayout() {
  const { isAuthenticated } = useAuth();
  if (isAuthenticated) return <Redirect href="/(tabs)" />;
  return <Stack />;
}
```

## EAS Build

### Configuration

```json
// eas.json
{
  "cli": { "version": ">= 12.0.0" },
  "build": {
    "development": {
      "developmentClient": true,
      "distribution": "internal",
      "ios": { "simulator": true },
      "env": { "API_URL": "http://localhost:3000" }
    },
    "preview": {
      "distribution": "internal",
      "ios": { "buildConfiguration": "Release" },
      "env": { "API_URL": "https://staging-api.example.com" }
    },
    "production": {
      "autoIncrement": true,
      "env": { "API_URL": "https://api.example.com" }
    }
  },
  "submit": {
    "production": {
      "ios": { "appleId": "you@example.com", "ascAppId": "123456789" },
      "android": { "serviceAccountKeyPath": "./google-services.json" }
    }
  }
}
```

```bash
# Build commands
eas build --profile development --platform ios
eas build --profile preview --platform all
eas build --profile production --platform all

# Submit to stores
eas submit --platform ios --latest
eas submit --platform android --latest

# Local build (no cloud)
eas build --local --profile development --platform ios
```

## EAS Update (OTA)

```bash
# Configure update
eas update:configure

# Publish update to a branch
eas update --branch production --message "Fix checkout button"

# Publish to preview channel
eas update --branch preview --message "New onboarding flow"

# Rollback: re-publish the previous good update
eas update --branch production --message "Rollback: revert checkout change"
```

### Runtime Version Policy

```json
// app.json
{
  "expo": {
    "runtimeVersion": {
      "policy": "appVersion"
    },
    "updates": {
      "url": "https://u.expo.dev/YOUR_PROJECT_ID"
    }
  }
}
```

| Policy | When to Use |
|--------|------------|
| `appVersion` | OTA for JS-only changes, new build for native changes |
| `nativeVersion` | Auto-detect native changes |
| `fingerprint` | Most precise — hashes native dependencies |
| Custom string | Manual control: `"1.0.0"` |

## Native Modules

### Expo Modules API

```typescript
// modules/my-module/index.ts
import { requireNativeModule } from 'expo-modules-core';

const MyModule = requireNativeModule('MyModule');

export function getDeviceId(): string {
  return MyModule.getDeviceId();
}

export function vibrate(duration: number): void {
  MyModule.vibrate(duration);
}
```

### Config Plugins

```typescript
// plugins/withCustomConfig.ts
import { ConfigPlugin, withInfoPlist, withAndroidManifest } from 'expo/config-plugins';

const withCustomConfig: ConfigPlugin = (config) => {
  config = withInfoPlist(config, (mod) => {
    mod.modResults.NSCameraUsageDescription = 'We need camera access for scanning';
    return mod;
  });

  config = withAndroidManifest(config, (mod) => {
    const mainApp = mod.modResults.manifest.application?.[0];
    if (mainApp) {
      mainApp.$['android:usesCleartextTraffic'] = 'false';
    }
    return mod;
  });

  return config;
};

export default withCustomConfig;
```

```json
// app.json
{ "expo": { "plugins": ["./plugins/withCustomConfig"] } }
```

## Common UI Patterns

### Image Handling

```tsx
import { Image } from 'expo-image';

<Image
  source={{ uri: 'https://example.com/photo.jpg' }}
  placeholder={blurhash}
  contentFit="cover"
  transition={200}
  style={{ width: 200, height: 200, borderRadius: 12 }}
/>
```

### Gesture + Animation

```tsx
import { Gesture, GestureDetector } from 'react-native-gesture-handler';
import Animated, { useSharedValue, useAnimatedStyle, withSpring } from 'react-native-reanimated';

function SwipeableCard() {
  const translateX = useSharedValue(0);

  const gesture = Gesture.Pan()
    .onUpdate((e) => { translateX.value = e.translationX; })
    .onEnd(() => { translateX.value = withSpring(0); });

  const animatedStyle = useAnimatedStyle(() => ({
    transform: [{ translateX: translateX.value }],
  }));

  return (
    <GestureDetector gesture={gesture}>
      <Animated.View style={[styles.card, animatedStyle]}>
        <Text>Swipe me</Text>
      </Animated.View>
    </GestureDetector>
  );
}
```

## Data Storage

| Solution | Use Case | Size Limit |
|----------|----------|------------|
| `AsyncStorage` | Simple key-value (settings, flags) | ~6MB |
| `expo-secure-store` | Tokens, credentials, secrets | 2KB per key |
| `expo-sqlite` | Structured relational data | Device storage |
| `expo-file-system` | Files, images, downloads | Device storage |
| MMKV (`react-native-mmkv`) | High-performance key-value | Device storage |

```tsx
// Secure token storage
import * as SecureStore from 'expo-secure-store';

async function saveToken(token: string) {
  await SecureStore.setItemAsync('auth_token', token);
}

async function getToken(): Promise<string | null> {
  return SecureStore.getItemAsync('auth_token');
}
```

## Push Notifications

```tsx
// lib/notifications.ts
import * as Notifications from 'expo-notifications';
import * as Device from 'expo-device';
import Constants from 'expo-constants';

Notifications.setNotificationHandler({
  handleNotification: async () => ({
    shouldShowAlert: true,
    shouldPlaySound: true,
    shouldSetBadge: true,
  }),
});

export async function registerForPushNotifications(): Promise<string | null> {
  if (!Device.isDevice) {
    console.warn('Push notifications require a physical device');
    return null;
  }

  const { status: existing } = await Notifications.getPermissionsAsync();
  let finalStatus = existing;

  if (existing !== 'granted') {
    const { status } = await Notifications.requestPermissionsAsync();
    finalStatus = status;
  }

  if (finalStatus !== 'granted') return null;

  const projectId = Constants.expoConfig?.extra?.eas?.projectId;
  const token = (await Notifications.getExpoPushTokenAsync({ projectId })).data;

  // Send token to your backend
  await fetch('https://api.example.com/push-token', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ token }),
  });

  return token;
}
```

## Authentication

```tsx
// hooks/useAuth.ts
import * as AuthSession from 'expo-auth-session';
import * as WebBrowser from 'expo-web-browser';
import { useEffect } from 'react';

WebBrowser.maybeCompleteAuthSession();

const discovery = AuthSession.useAutoDiscovery('https://auth.example.com');

export function useAuth() {
  const [request, response, promptAsync] = AuthSession.useAuthRequest(
    {
      clientId: 'YOUR_CLIENT_ID',
      redirectUri: AuthSession.makeRedirectUri({ scheme: 'myapp' }),
      scopes: ['openid', 'profile', 'email'],
    },
    discovery
  );

  useEffect(() => {
    if (response?.type === 'success') {
      const { code } = response.params;
      exchangeCodeForToken(code);
    }
  }, [response]);

  return { request, promptAsync };
}
```

## Testing

### Jest + React Native Testing Library

```tsx
// __tests__/LoginScreen.test.tsx
import { render, fireEvent, waitFor } from '@testing-library/react-native';
import LoginScreen from '@/app/(auth)/login';

jest.mock('@/hooks/useAuth', () => ({
  useAuth: () => ({
    login: jest.fn().mockResolvedValue(true),
    isLoading: false,
  }),
}));

describe('LoginScreen', () => {
  it('submits login form', async () => {
    const { getByLabelText, getByRole } = render(<LoginScreen />);

    fireEvent.changeText(getByLabelText('Email'), 'user@test.com');
    fireEvent.changeText(getByLabelText('Password'), 'password123');
    fireEvent.press(getByRole('button', { name: 'Sign In' }));

    await waitFor(() => {
      expect(mockLogin).toHaveBeenCalledWith('user@test.com', 'password123');
    });
  });
});
```

### EAS Build + Test

```json
// eas.json — add test profile
{
  "build": {
    "test": {
      "ios": {
        "simulator": true,
        "buildConfiguration": "Debug"
      },
      "env": { "EAS_BUILD_RUNNER": "eas-build" }
    }
  }
}
```

## Common Mistakes

| Mistake | Fix |
|---------|-----|
| Using `react-navigation` install instead of Expo Router | Expo Router wraps react-navigation — use `expo-router` directly |
| Hardcoding API URLs | Use `eas.json` env variables per build profile |
| Not handling permissions gracefully | Always check permission status before requesting |
| OTA update with native code changes | Native changes require new EAS Build — OTA is JS-only |
| Missing `expo-dev-client` in dev | Install for custom native module development builds |
| Testing on simulator only | Always test on physical device before release |
| Not configuring `runtimeVersion` | Required for EAS Update to match builds correctly |

## Quick Reference

```bash
# Development
npx expo start                        # Start dev server
npx expo start --clear                # Clear cache and start
npx expo start --ios                  # Open iOS simulator
npx expo start --android              # Open Android emulator

# EAS
eas build --profile development       # Dev build
eas build --profile production        # Production build
eas update --branch production        # OTA update
eas submit --platform ios             # Submit to App Store

# Dependencies
npx expo install expo-image expo-router  # Install compatible versions
npx expo-doctor                          # Check for issues

# Testing
npx jest                                 # Run tests
npx jest --watch                         # Watch mode
```
