import zipfile
import os

# Definimos los archivos necesarios para reconstruir el proyecto móvil en Android Studio
project_files_v2 = {
    "app/src/main/res/values/strings.xml": """<resources>
    <string name="app_name">Primer Proyecto Android</string>
    <string name="welcome_message">Welcome</string>
    <string name="enter_button">Enter</string>
</resources>""",
    
    "app/src/main/res/values-es/strings.xml": """<resources>
    <string name="app_name">Primer Proyecto Android</string>
    <string name="welcome_message">Bienvenido</string>
    <string name="enter_button">Entrar</string>
</resources>""",

    "app/src/main/res/values-fr/strings.xml": """<resources>
    <string name="app_name">Premier Projet Android</string>
    <string name="welcome_message">Bienvenue</string>
    <string name="enter_button">Entrer</string>
</resources>""",

    "app/src/main/res/values-de/strings.xml": """<resources>
    <string name="app_name">Mein erstes Android-Projekt</string>
    <string name="welcome_message">Willkommen</string>
    <string name="enter_button">Betreten</string>
</resources>""",

    "app/src/main/java/com/example/primerproyecto/MainActivity.kt": """package com.example.primerproyecto

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    MainScreen()
                }
            }
        }
    }
}

@Composable
fun MainScreen() {
    Box(
        modifier = Modifier.fillMaxSize()
    ) {
        // Fondo adaptable (Soporte multi-pantalla y orientación)
        Box(
            modifier = Modifier
                .fillMaxSize()
                .background(Color(0xFF2196F3))
        )

        // Contenido central responsivo
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(24.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.Center
        ) {
            Text(
                text = stringResource(id = R.string.welcome_message),
                fontSize = 36.sp,
                color = Color.White,
                modifier = Modifier.padding(bottom = 32.dp)
            )

            Button(
                onClick = { /* Acción por defecto */ },
                colors = ButtonDefaults.buttonColors(containerColor = Color.White, contentColor = Color(0xFF2196F3)),
                modifier = Modifier
                    .widthIn(min = 160.dp, max = 320.dp)
                    .height(55.dp)
            ) {
                Text(
                    text = stringResource(id = R.string.enter_button),
                    fontSize = 20.sp
                )
            }
            
            Spacer(modifier = Modifier.height(60.dp))

            // Representación de icono central
            Text("🤖", fontSize = 60.sp)
        }
    }
}""",
    
    "README.md": """# Mi Primer Proyecto Android

Aplicación móvil base adaptable e internacionalizada que cumple con los requerimientos de la entrega.

## Características:
- **Internacionalización:** Soporte nativo para Inglés, Español, Francés y Alemán de forma dinámica.
- **Diseño Responsivo:** Soporte multi-pantalla y adaptabilidad para cambios de orientación vertical/horizontal usando Jetpack Compose.
"""
}

# Generar un nuevo archivo comprimido ZIP con un nombre actualizado
new_zip_filename = "Proyecto_Android_Entregable.zip"
with zipfile.ZipFile(new_zip_filename, 'w', zipfile.ZIP_DEFLATED) as new_zipf:
    for path, text_content in project_files_v2.items():
        new_zipf.writestr(path, text_content)

print(f"Archivo {new_zip_filename} regenerado correctamente.")