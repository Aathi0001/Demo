{
  "project": {},
  "tracks": { 
    "visual": {},
    "text": {},
    "audio": {}
  },
  "export": {}
}




"visual" : {
  // VISUAL TRACKS
  //
  // There are only two visual tracks:
  //
  // "background" = Main background of the video.
  // "overlay"    = Images, transparent PNGs, logos, stickers,
  //                GIFs and videos displayed over the background.
  //
  // Both tracks use exactly the same clip structure.
  //
  // The clip's "type" identifies its media format:
  // "image" = Static image (JPG, JPEG, PNG, WebP, etc.).
  // "gif"   = Animated GIF.
  // "video" = Video file (MP4, MOV, WebM, etc.).
  //
  // z_index controls visual stacking order.
  // Lower number = behind; higher number = in front.
  //
  // Suggested track defaults:
  // background = 0
  // overlay    = 1
  //
  // These are defaults, not restrictions.
  // You can change z_index to control the actual layer order.

  "background": {
    // Visual stacking position of the background track.
    // Default: 0.
    "z_index": 0,

    // Contains all clips belonging to this track.
    "clips": [
      {
        // Unique identifier for this clip.
        // Must be unique within the project.
        "id": "background_001",

        // Media format.
        // Allowed values:
        // "image" = Static image.
        // "gif"   = Animated GIF.
        // "video" = Video file.
        "type": "image",

        // Timeline starting position in seconds.
        // 0 = starts at the beginning of the video.
        // 5 = starts 5 seconds into the video.
        // Must be 0 or greater.
        // Default: 0.
        "start": 0,

        // How long the clip occupies the timeline, in seconds.
        // Must be greater than 0.
        "duration": 10,

        // Relative path to the media file.
        // The file must exist in the project or asset directory.
        "source": "assets/images/image1.jpg",

        // Whether this clip should be rendered.
        // true  = render the clip.
        // false = skip the clip.
        // Default: true.
        "enabled": true,

        // Controls how media fits inside its display area.
        //
        // "cover"   = fill the area; crop excess content.
        // "contain" = show the entire media; empty space may remain.
        // "fill"    = stretch media to fill the area.
        // "none"    = use original media dimensions.
        //
        // Default: "cover".
        "fit": "cover",

        // Position of the media's top-left corner.
        // Coordinates are measured in pixels from the
        // top-left corner of the project frame.
        //
        // x = horizontal position.
        // y = vertical position.
        //
        // Default: x=0, y=0.
        "position": {
          "x": 0,
          "y": 0
        },

        // Display dimensions in pixels.
        // width  = displayed width.
        // height = displayed height.
        //
        // For a full-frame background, use project resolution.
        // Default: project frame dimensions.
        "size": {
          "width": 1920,
          "height": 1080
        },

        // Controls visual transparency.
        // Allowed range: 0 to 1.
        //
        // 0   = completely invisible.
        // 0.5 = 50% opacity.
        // 1   = completely visible.
        //
        // Default: 1.
        "opacity": 1,

        // Rotates the media around its centre.
        // 0   = no rotation.
        // 90  = 90 degrees clockwise.
        // -90 = 90 degrees counterclockwise.
        //
        // Unit: degrees.
        // Default: 0.
        "rotation": 0,

        // Playback settings.
        //
        // Applicable only when type = "gif" or "video".
        // Not required for static images.
        "playback": {

          // Controls playback speed.
          // 0.5 = half speed.
          // 1   = normal speed.
          // 2   = double speed.
          //
          // Must be greater than 0.
          // Default: 1.
          "speed": 1,

          // Controls repetition when the source finishes.
          // true  = repeat until the timeline clip ends.
          // false = do not repeat.
          //
          // Default: false.
          "loop": false,

          // Controls playback direction.
          // true  = play backwards.
          // false = play normally.
          //
          // Default: false.
          "reverse": false
        },

        // Original audio embedded inside a video file.
        //
        // Include this object only when type = "video".
        // It is not needed for image or GIF clips.
        //
        // This controls the video's original audio,
        // not the separate background music or voice-over tracks.
        "audio": {

          // Enables or mutes the video's original audio.
          // true  = audio enabled.
          // false = audio muted.
          //
          // Default: true.
          "enabled": true,

          // Original audio volume multiplier.
          //
          // 0   = mute.
          // 0.5 = half volume.
          // 1   = original volume.
          // 2   = twice the original volume.
          //
          // Must be 0 or greater.
          // Default: 1.
          "volume": 1,

          // Gradually increases audio volume at clip start.
          // Unit: seconds.
          // 0 = no fade-in.
          // Default: 0.
          "fade_in": 0,

          // Gradually decreases audio volume at clip end.
          // Unit: seconds.
          // 0 = no fade-out.
          // Default: 0.
          "fade_out": 0,

          // Controls left/right stereo audio balance.
          //
          // -1 = completely left.
          //  0 = centre.
          //  1 = completely right.
          //
          // Allowed range: -1 to 1.
          // Default: 0.
          "pan": 0
        },

        // Visual effects applied to this clip.
        // Effects are processed in the order listed.
        //
        // Use [] when no effects are needed.
        "effects": [
          {
            // Effect name.
            //
            // Proposed supported effects:
            // "brightness" = adjust light intensity.
            // "contrast"   = adjust light/dark difference.
            // "saturation" = adjust colour intensity.
            // "blur"       = soften the image.
            // "grayscale"  = remove colour.
            // "sepia"      = apply a warm brown tone.
            // "vignette"   = darken the edges.
            // "sharpen"    = increase apparent sharpness.
            "type": "brightness",

            // Settings for the selected effect.
            // Parameters depend on the effect type.
            "parameters": {

              // Brightness adjustment.
              // Suggested range: -1 to 1.
              //
              // 0    = unchanged.
              // 0.1  = slightly brighter.
              // -0.1 = slightly darker.
              "value": 0.1
            }
          }
        ],

        // Controls how the clip appears and disappears.
        "transition": {

          // Transition when the clip starts.
          "in": {

            // Allowed types:
            // "none"     = no transition.
            // "fade"     = gradually appears.
            // "dissolve" = blends into visibility.
            // "wipe"     = reveals in a directional movement.
            // "slide"    = enters with sliding movement.
            "type": "fade",

            // Transition duration in seconds.
            // 0 = no transition.
            "duration": 1

            // Optional for wipe and slide.
            // Allowed: "left", "right", "top", "bottom".
            // "direction": "left"
          },

          // Transition when the clip ends.
          "out": {
            "type": "fade",
            "duration": 1
          }
        },

        // Animates clip properties over time.
        //
        // Each property has its own array of keyframes.
        // Keyframe time is relative to this clip's start.
        //
        // Example:
        // Clip starts at 5 seconds.
        // Keyframe time = 2 seconds.
        // Actual video time = 7 seconds.
        "keyframes": {

          // Opacity animation.
          "opacity": [
            {
              // Time relative to clip start, in seconds.
              "time": 0,

              // Opacity value at this time.
              // Range: 0 to 1.
              "value": 0,

              // Controls interpolation from this keyframe
              // towards the next keyframe.
              //
              // "linear"      = constant speed.
              // "ease_in"     = starts slowly.
              // "ease_out"    = finishes slowly.
              // "ease_in_out" = starts and finishes slowly.
              // "hold"        = maintains this value until
              //                 the next keyframe.
              "interpolation": "linear"
            },
            {
              "time": 1,
              "value": 1,
              "interpolation": "ease_out"
            }
          ],

          // Horizontal position animation.
          // Moves from x=0 to x=500 over 5 seconds.
          "position.x": [
            {
              "time": 0,
              "value": 0,
              "interpolation": "linear"
            },
            {
              "time": 5,
              "value": 500,
              "interpolation": "ease_in_out"
            }
          ]

          // Other possible animated properties:
          //
          // "position.y"  = vertical movement.
          // "size.width"  = animate width.
          // "size.height" = animate height.
          // "rotation"    = animate rotation.
          // "opacity"     = animate transparency.
          // "brightness"  = animate brightness.
          //
          // "volume"      = animate embedded video audio volume.
          // Only applicable when type = "video".
        }
      }
    ]
  },

  // OVERLAY TRACK
  //
  // Uses exactly the same clip properties as background.
  //
  // Can contain:
  // - Static images and transparent PNGs.
  // - Logos, stickers and decorative images.
  // - Animated GIFs.
  // - Video clips.
  //
  // The clip's "type" determines the media processing.
  // If type = "video", the optional audio object can be included.
  // If type = "gif", playback settings can be included.
  //
  // Default z_index: 1.
  "overlay": {
    "z_index": 1,

    // All overlay clips are stored here.
    "clips": []
  }
}









"text":
{
  // TEXT TRACKS
  //
  // There are three text tracks:
  //
  // "titles"    = Main headings and important text.
  // "subtitles" = Spoken dialogue, lyrics and translations.
  // "captions"  = Additional explanations and descriptions.
  //
  // All three tracks use the same clip structure.
  //
  // z_index controls visual stacking order.
  // Higher number = displayed in front.
  //
  // Suggested defaults:
  // titles    = 5
  // subtitles = 6
  // captions  = 7
  //
  // These are defaults, not restrictions.

  "titles": {
    // Visual stacking position of the title track.
    // Default: 5.
    "z_index": 5,

    // Contains all title clips.
    "clips": [
      {
        // Unique identifier for this clip.
        // Must be unique within the project.
        "id": "title_001",

        // Text to display in the video.
        // Supports multiple lines using \n.
        "content": "The Future of Technology",

        // Timeline starting position in seconds.
        // 0 = starts at the beginning of the video.
        // Default: 0.
        "start": 0,

        // How long the text remains on screen, in seconds.
        // Must be greater than 0.
        "duration": 5,

        // Whether this text clip should be rendered.
        // true  = display the text.
        // false = skip the text.
        // Default: true.
        "enabled": true,

        // Font family.
        // Must refer to an available font.
        // Example: Arial, Roboto, Poppins.
        // Default: Arial.
        "font": "Arial",

        // Font size in pixels.
        // Larger number = larger text.
        // Default: 48.
        "font_size": 48,

        // Text colour.
        // Supports standard colour names or HEX values.
        // Examples: "white", "#FFFFFF", "#FF0000".
        // Default: "#FFFFFF".
        "color": "#FFFFFF",

        // Makes text bold.
        // true  = bold.
        // false = normal.
        // Default: false.
        "bold": true,

        // Makes text italic.
        // true  = italic.
        // false = normal.
        // Default: false.
        "italic": false,

        // Controls horizontal text alignment.
        // "left"   = align left.
        // "center" = align centre.
        // "right"  = align right.
        // Default: "center".
        "alignment": "center",

        // Controls vertical alignment inside the text area.
        // "top"    = align to top.
        // "center" = align to middle.
        // "bottom" = align to bottom.
        // Default: "center".
        "vertical_alignment": "center",

        // Position of the text area's top-left corner.
        // Coordinates are measured in pixels from the
        // top-left corner of the project frame.
        //
        // x = horizontal position.
        // y = vertical position.
        // Default: x=0, y=0.
        "position": {
          "x": 400,
          "y": 400
        },

        // Dimensions of the text area in pixels.
        // width  = maximum text area width.
        // height = maximum text area height.
        //
        // Text may wrap to multiple lines inside this area.
        "size": {
          "width": 1120,
          "height": 200
        },

        // Distance between lines of text.
        // Unit: multiplier.
        // 1 = normal line spacing.
        // 1.5 = larger line spacing.
        // Default: 1.
        "line_spacing": 1,

        // Distance between individual characters.
        // Unit: pixels.
        // 0 = normal character spacing.
        // Default: 0.
        "letter_spacing": 0,

        // Controls text transparency.
        // 0   = completely invisible.
        // 0.5 = 50% opacity.
        // 1   = completely visible.
        // Default: 1.
        "opacity": 1,

        // Rotates the text around its centre.
        // Unit: degrees.
        // 0 = no rotation.
        // Default: 0.
        "rotation": 0,

        // Optional background behind the text.
        // Useful for subtitles or highlighted text.
        "background": {
          // Background colour.
          "color": "#000000",

          // Background transparency.
          // Range: 0 to 1.
          "opacity": 0.5,

          // Space between text and background edges.
          // Unit: pixels.
          "padding": 12,

          // Rounded corner radius.
          // Unit: pixels.
          // 0 = square corners.
          "radius": 8
        },

        // Optional outline around each text character.
        "outline": {
          // Outline colour.
          "color": "#000000",

          // Outline thickness in pixels.
          // 0 = no outline.
          "width": 2
        },

        // Optional shadow behind the text.
        "shadow": {
          // Shadow colour.
          "color": "#000000",

          // Shadow transparency.
          // Range: 0 to 1.
          "opacity": 0.5,

          // Horizontal shadow distance in pixels.
          "offset_x": 2,

          // Vertical shadow distance in pixels.
          "offset_y": 2,

          // Shadow softness in pixels.
          "blur": 4
        },

        // Controls how the text appears and disappears.
        "transition": {
          "in": {
            // "none"     = no transition.
            // "fade"     = gradually appears.
            // "dissolve" = blends into visibility.
            // "slide"    = enters with sliding movement.
            // "wipe"     = reveals in a directional movement.
            "type": "fade",

            // Transition duration in seconds.
            "duration": 1

            // Optional for slide and wipe.
            // Allowed: "left", "right", "top", "bottom".
            // "direction": "left"
          },

          "out": {
            "type": "fade",
            "duration": 1
          }
        },

        // Animates text properties over time.
        //
        // Keyframe time is relative to this text clip's start.
        //
        // Example:
        // Clip starts at 5 seconds.
        // Keyframe time = 2 seconds.
        // Actual video time = 7 seconds.
        "keyframes": {

          // Text transparency animation.
          "opacity": [
            {
              "time": 0,
              "value": 0,
              "interpolation": "linear"
            },
            {
              "time": 1,
              "value": 1,
              "interpolation": "ease_out"
            }
          ],

          // Horizontal movement animation.
          "position.x": [
            {
              "time": 0,
              "value": 400,
              "interpolation": "linear"
            },
            {
              "time": 2,
              "value": 600,
              "interpolation": "ease_in_out"
            }
          ]

          // Other possible animated properties:
          //
          // "position.y" = vertical movement.
          // "size.width" = animate text area width.
          // "size.height" = animate text area height.
          // "font_size"  = animate text size.
          // "rotation"   = animate text rotation.
          // "opacity"    = animate transparency.
          //
          // Keyframe interpolation:
          // "linear"      = constant speed.
          // "ease_in"     = starts slowly.
          // "ease_out"    = finishes slowly.
          // "ease_in_out" = starts and finishes slowly.
          // "hold"        = maintains the value until
          //                 the next keyframe.
        }
      }
    ]
  },

  // SUBTITLE TRACK
  //
  // Used for spoken dialogue, lyrics and translations.
  //
  // Uses exactly the same text clip structure as titles.
  //
  // Example:
  // "content": "The stars are shining brightly."
  // "start": 5
  // "duration": 3
  //
  // Default z_index: 6.
  "subtitles": {
    "z_index": 6,
    "clips": []
  },

  // CAPTION TRACK
  //
  // Used for additional explanations, descriptions,
  // educational information and highlighted text.
  //
  // Uses exactly the same text clip structure as titles.
  //
  // Example:
  // "content": "Technology changes the way we live."
  // "start": 10
  // "duration": 5
  //
  // Default z_index: 7.
  "captions": {
    "z_index": 7,
    "clips": []
  }
}





{
  // AUDIO TRACKS
  //
  // There are five audio tracks:
  //
  // "bg_music"       = Background music.
  // "voice_over"     = Narration, dialogue and singing.
  // "sfx"            = Individual sound effects.
  // "ambient_sound"  = Environmental background sounds.
  // "music_accents"  = Short musical highlights and accents.
  //
  // All five tracks use the same clip structure.
  //
  // Unlike visual tracks, audio tracks do not need z_index.
  // Their playback can overlap and multiple clips can play
  // simultaneously.
  //
  // Each clip has its own volume, timing and audio settings.

  "bg_music": {
    "clips": [
      {
        // Unique identifier for this audio clip.
        // Must be unique within the project.
        "id": "bg_music_001",

        // Relative path to the audio file.
        // Supported formats depend on the audio decoder.
        // Examples: MP3, WAV, AAC, FLAC, OGG.
        "source": "assets/audio/background_music.mp3",

        // Timeline starting position in seconds.
        // 0 = starts at the beginning of the video.
        // Default: 0.
        "start": 0,

        // How long the audio occupies the timeline, in seconds.
        // Must be greater than 0.
        "duration": 30,

        // Position inside the original audio file where playback
        // should begin.
        // Unit: seconds.
        // Default: 0.
        "source_start": 0,

        // Position inside the original audio file where playback
        // should stop.
        // Optional. If omitted, use the remaining source audio.
        // Unit: seconds.
        // Must be greater than source_start.
        "source_end": 30,

        // Whether this audio clip should be included.
        // true  = play the audio.
        // false = skip the clip.
        // Default: true.
        "enabled": true,

        // Audio volume multiplier.
        //
        // 0   = mute.
        // 0.5 = half volume.
        // 1   = original volume.
        // 2   = twice the original volume.
        //
        // Must be 0 or greater.
        // Default: 1.
        "volume": 0.5,

        // Playback speed.
        // 0.5 = half speed.
        // 1   = normal speed.
        // 2   = double speed.
        //
        // Must be greater than 0.
        // Default: 1.
        "speed": 1,

        // Controls repetition when the audio finishes.
        // true  = repeat until the timeline clip ends.
        // false = do not repeat.
        // Default: false.
        "loop": false,

        // Controls playback direction.
        // true  = play backwards.
        // false = play normally.
        // Default: false.
        "reverse": false,

        // Gradually increases audio volume at the beginning.
        // Unit: seconds.
        // 0 = no fade-in.
        // Default: 0.
        "fade_in": 2,

        // Gradually decreases audio volume at the end.
        // Unit: seconds.
        // 0 = no fade-out.
        // Default: 3,

        // Controls left/right stereo audio balance.
        //
        // -1 = completely left.
        //  0 = centre.
        //  1 = completely right.
        //
        // Allowed range: -1 to 1.
        // Default: 0.
        "pan": 0,

        // Optional audio effects.
        // Effects are processed in the order listed.
        //
        // Use [] when no effects are needed.
        "effects": [
          {
            // Proposed supported effects:
            // "equalizer" = adjust frequency ranges.
            // "bass"      = increase or decrease bass.
            // "treble"    = increase or decrease treble.
            // "reverb"    = add an echo-like room effect.
            // "echo"      = repeat the sound after a delay.
            // "compressor"= control dynamic volume differences.
            // "normalize" = adjust overall loudness.
            // "noise_reduction" = reduce background noise.
            "type": "equalizer",

            // Settings depend on the selected effect.
            "parameters": {
              "value": 0
            }
          }
        ],

        // Animates audio properties over time.
        "keyframes": {

          // Volume animation.
          "volume": [
            {
              // Time relative to this clip's start, in seconds.
              "time": 0,

              // Volume multiplier at this time.
              "value": 0,

              // Interpolation towards the next keyframe.
              // "linear"      = constant change.
              // "ease_in"     = starts slowly.
              // "ease_out"    = finishes slowly.
              // "ease_in_out" = starts and finishes slowly.
              // "hold"        = maintains the value.
              "interpolation": "linear"
            },
            {
              "time": 2,
              "value": 0.5,
              "interpolation": "ease_out"
            }
          ],

          // Other possible animated properties:
          //
          // "pan"   = animate stereo balance.
          // "speed" = animate playback speed.
        }
      }
    ]
  },

  // VOICE-OVER TRACK
  //
  // Used for:
  // - Narration.
  // - Character dialogue.
  // - Spoken explanations.
  // - Singing and lyrics.
  //
  // Uses exactly the same audio clip structure as bg_music.
  "voice_over": {
    "clips": []
  },

  // SOUND EFFECTS TRACK
  //
  // Used for individual sound effects:
  // - Footsteps.
  // - Door opening.
  // - Clicking sounds.
  // - Bells and explosions.
  //
  // Uses exactly the same audio clip structure.
  "sfx": {
    "clips": []
  },

  // AMBIENT SOUND TRACK
  //
  // Used for continuous environmental sounds:
  // - Rain.
  // - Wind.
  // - Birds.
  // - Traffic.
  // - Ocean waves.
  //
  // Uses exactly the same audio clip structure.
  "ambient_sound": {
    "clips": []
  },

  // MUSIC ACCENTS TRACK
  //
  // Used for short musical highlights:
  // - Dramatic musical hits.
  // - Scene transition sounds.
  // - Short musical emphasis.
  // - Important moment highlights.
  //
  // Uses exactly the same audio clip structure.
  "music_accents": {
    "clips": []
  }
}

