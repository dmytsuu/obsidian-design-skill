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

    // Black Mirror. Smoked: system blur darkened toward black so the face over #000000 stays within
    // #000000-#101010 (a plain .ultraThinMaterial reads grey and is not Obsidian). Reduced transparency or
    // increased contrast removes live sampling only: the Polished face, internal reflection, and asymmetric
    // edge stay. Increased contrast adds a visible boundary.
    @ViewBuilder
    private func mirror<S: InsettableShape>(_ shape: S) -> some View {
        let opaque = reduceTransparency || contrast == .increased
        ZStack {
            if opaque {
                shape.fill(LinearGradient(colors: [ObsidianTokens.materialBlackMirrorPolishedFaceTop,
                                                   ObsidianTokens.materialBlackMirrorPolishedFaceBottom],
                                          startPoint: .top, endPoint: .bottom))
            } else {
                shape.fill(.ultraThinMaterial)
                shape.fill(Color.black.opacity(ObsidianTokens.materialBlackMirrorSmokedOpacity))
            }
            // Internal reflection: soft band across the upper face.
            shape.fill(LinearGradient(colors: [.white.opacity(ObsidianTokens.materialBlackMirrorInternalReflection), .clear],
                                      startPoint: .top, endPoint: UnitPoint(x: 0.5, y: 0.42)))
            // Key edge at the upper-left (-120 degrees), faint counter edge at the lower-right.
            shape.strokeBorder(LinearGradient(stops: [
                .init(color: .white.opacity(ObsidianTokens.materialBlackMirrorEdgePeak), location: 0),
                .init(color: .white.opacity(0.04), location: 0.36),
                .init(color: .white.opacity(0.025), location: 0.65),
                .init(color: .white.opacity(ObsidianTokens.materialBlackMirrorEdgeCounterPeak), location: 1),
            ], startPoint: .topLeading, endPoint: .bottomTrailing), lineWidth: ObsidianTokens.materialBlackMirrorEdgeThickness)
            if contrast == .increased {
                shape.strokeBorder(ObsidianTokens.colorLineControlBoundary, lineWidth: 1)
            }
        }
        .shadow(color: .black.opacity(0.6), radius: 16, y: 9)
    }

    private func transition(to next: RunState) {
        if reduceMotion {
            state = next
        } else {
            withAnimation(.spring(duration: ObsidianTokens.motionMorph, bounce: 0)) { state = next }
        }
    }
}
