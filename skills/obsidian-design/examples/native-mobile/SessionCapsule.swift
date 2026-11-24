// Obsidian native reference: Mirror Action that morphs into a Morph Capsule (SwiftUI, iOS 17+).
// Status: not compiled. No Swift toolchain was available. Build and test in Xcode before use.
// Tokens come from tokens/generated/ObsidianTokens.swift.
import SwiftUI

enum RunState { case idle, running, paused }

struct SessionCapsule: View {
    @Binding var state: RunState
    let elapsed: String

    @Namespace private var shape
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @Environment(\.accessibilityReduceTransparency) private var reduceTransparency
    @Environment(\.colorSchemeContrast) private var contrast

    var body: some View {
        Group {
            if state == .idle {
                Button("Start run") { transition(to: .running) }
                    .font(.system(size: 17, weight: .semibold))
                    .padding(.horizontal, 28)
                    .frame(minHeight: 56)
                    .background(mirror(RoundedRectangle(cornerRadius: ObsidianTokens.radiusControl)))
                    .matchedGeometryEffect(id: "session", in: shape)
            } else {
                HStack(spacing: 4) {
                    Text(elapsed)
                        .font(.system(size: 20, weight: .medium, design: .monospaced))
                        .monospacedDigit()
                        .foregroundStyle(state == .paused ? ObsidianTokens.colorTextSecondary : ObsidianTokens.colorTextStrong)
                        .accessibilityLabel("Elapsed \(elapsed)")
                        .padding(.leading, 20)
                    Button(state == .paused ? "Resume" : "Pause") {
                        // Frequent toggle: no shape animation.
                        state = state == .paused ? .running : .paused
                    }
                    .frame(minWidth: 44, minHeight: 48)
                    .padding(.horizontal, 14)
                    Button("End") { transition(to: .idle) }
                        .frame(minWidth: 44, minHeight: 48)
                        .padding(.horizontal, 14)
                }
                .frame(minHeight: 56)
                .background(mirror(Capsule()))
                .matchedGeometryEffect(id: "session", in: shape)
                .accessibilityElement(children: .contain)
                .accessibilityLabel("Run in progress")
            }
        }
        .foregroundStyle(ObsidianTokens.colorTextStrong)
    }

    // Black Mirror: system blur darkened toward black so the face over #000000 stays within #000000-#101010.
    // A plain .ultraThinMaterial reads grey and is not Obsidian. Reduced transparency or increased contrast
    // falls back to Solid Black.
    @ViewBuilder
    private func mirror<S: Shape>(_ shape: S) -> some View {
        if reduceTransparency || contrast == .increased {
            shape.fill(ObsidianTokens.materialBlackMirrorOpaqueFallback)
        } else {
            ZStack {
                shape.fill(.ultraThinMaterial)
                shape.fill(Color.black.opacity(ObsidianTokens.materialBlackMirrorSmokedOpacity))
            }
            .shadow(color: .black.opacity(0.6), radius: 16, y: 9)
        }
    }

    private func transition(to next: RunState) {
        if reduceMotion {
            state = next
        } else {
            withAnimation(.spring(duration: ObsidianTokens.motionMorph, bounce: 0)) { state = next }
        }
    }
}
