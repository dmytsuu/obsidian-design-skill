// Obsidian native reference: Mirror Action that morphs into a Morph Capsule (Jetpack Compose, Material 3).
// Status: not compiled. No Kotlin or Android toolchain was available. Build and test before use.
// Tokens come from tokens/generated/ObsidianTokens.kt.
package design.obsidian.examples

import android.provider.Settings
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.SizeTransform
import androidx.compose.animation.togetherWith
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.heightIn
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.Shape
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.semantics
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import design.obsidian.tokens.ObsidianTokens

enum class RunState { Idle, Running, Paused }

@Composable
fun SessionCapsule(state: RunState, elapsed: String, onChange: (RunState) -> Unit) {
    val context = LocalContext.current
    // Android exposes reduced motion as an animator duration scale of 0.
    val reduceMotion = Settings.Global.getFloat(context.contentResolver, Settings.Global.ANIMATOR_DURATION_SCALE, 1f) == 0f
    val morphMs = if (reduceMotion) 0 else ObsidianTokens.motionMorph

    // F2 Polished Black Mirror: the illustrative Android profile has no verified backdrop blur, so this control
    // uses the static polished face, internal reflection, and asymmetric edge. No live sampling is needed.
    AnimatedContent(
        targetState = state == RunState.Idle,
        transitionSpec = {
            fadeIn(tween(morphMs)) togetherWith fadeOut(tween(ObsidianTokens.motionExit.coerceAtMost(morphMs))) using
                SizeTransform(clip = true) { _, _ -> tween(morphMs) }
        },
        label = "session",
    ) { idle ->
        if (idle) {
            TextButton(
                onClick = { onChange(RunState.Running) },
                modifier = Modifier
                    .heightIn(min = 56.dp)
                    .polishedMirror(RoundedCornerShape(ObsidianTokens.radiusControl)),
            ) {
                Text("Start run", color = ObsidianTokens.colorTextStrong, fontWeight = FontWeight.SemiBold, fontSize = 17.sp)
            }
        } else {
            Row(
                modifier = Modifier
                    .heightIn(min = 56.dp)
                    .polishedMirror(RoundedCornerShape(50))
                    .padding(start = 20.dp, end = 4.dp)
                    .semantics { contentDescription = "Run in progress" },
                verticalAlignment = Alignment.CenterVertically,
                horizontalArrangement = Arrangement.spacedBy(4.dp),
            ) {
                Text(
                    elapsed,
                    fontFamily = FontFamily.Monospace,
                    fontSize = 20.sp,
                    color = if (state == RunState.Paused) ObsidianTokens.colorTextSecondary else ObsidianTokens.colorTextStrong,
                )
                // Frequent toggle: state changes in place without a size animation.
                TextButton(onClick = { onChange(if (state == RunState.Paused) RunState.Running else RunState.Paused) }) {
                    Text(if (state == RunState.Paused) "Resume" else "Pause", color = ObsidianTokens.colorTextStrong)
                }
                TextButton(onClick = { onChange(RunState.Idle) }) {
                    Text("End", color = ObsidianTokens.colorTextStrong)
                }
            }
        }
    }
}

// Polished Black Mirror: #101010 -> #030303 face, soft internal reflection, 1 dp asymmetric edge
// (key at the upper-left, faint counter edge at the lower-right).
fun Modifier.polishedMirror(shape: Shape): Modifier = this
    .background(
        Brush.verticalGradient(listOf(ObsidianTokens.materialBlackMirrorPolishedFaceTop, ObsidianTokens.materialBlackMirrorPolishedFaceBottom)),
        shape,
    )
    .background(
        Brush.verticalGradient(
            0f to Color.White.copy(alpha = ObsidianTokens.materialBlackMirrorInternalReflection),
            0.42f to Color.Transparent,
        ),
        shape,
    )
    .border(
        ObsidianTokens.materialBlackMirrorEdgeThickness,
        Brush.linearGradient(
            0f to Color.White.copy(alpha = ObsidianTokens.materialBlackMirrorEdgePeak),
            0.36f to Color.White.copy(alpha = 0.04f),
            0.65f to Color.White.copy(alpha = 0.025f),
            1f to Color.White.copy(alpha = ObsidianTokens.materialBlackMirrorEdgeCounterPeak),
        ),
        shape,
    )
