plugins {
    id("com.android.application") version "7.0.4"  // Убедитесь, что версия актуальна
    kotlin("android") version "1.5.31"
}

android {
    compileSdk = 31

    defaultConfig {
        applicationId = "com.example.pythonide"
        minSdk = 21
        targetSdk = 31
        versionCode = 1
        versionName = "1.0"
    }

    buildTypes {
        getByName("release") {
            isMinified = false
        }
    }
}

dependencies {
    implementation("org.jetbrains.kotlin:kotlin-stdlib:1.5.31")
}