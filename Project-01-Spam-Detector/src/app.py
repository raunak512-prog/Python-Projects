import tkinter as tk
import joblib
import os
import sys


# ============================================================
# 1. FIND MODEL / VECTORIZE FILES
# ============================================================
#
# This function makes the application work in BOTH situations:
#
# 1. Running normally from PyCharm
# 2. Running as a PyInstaller EXE
#
# In PyCharm:
#
# Project-01-Spam-Detector/
# ├── spam_model.pkl
# ├── tfidf_vectorizer.pkl
# └── src/
#     └── app.py
#
# In the EXE:
# PyInstaller puts the bundled files into its runtime folder.
# ============================================================

def resource_path(filename):

    # Check whether the program is running as a
    # PyInstaller executable.
    if getattr(sys, "frozen", False):

        # PyInstaller's temporary/bundled resource directory.
        base_path = sys._MEIPASS

    else:

        # Normal Python/PyCharm execution.
        #
        # __file__ = .../Project-01-Spam-Detector/src/app.py
        #
        # dirname(__file__) = .../Project-01-Spam-Detector/src
        #
        # ".." moves us to the project root.
        base_path = os.path.abspath(
            os.path.join(
                os.path.dirname(__file__),
                ".."
            )
        )

    # Return the complete path to the requested file.
    return os.path.join(
        base_path,
        filename
    )


# ============================================================
# 2. LOAD TRAINED MACHINE LEARNING MODEL
# ============================================================

model = joblib.load(
    resource_path("spam_model.pkl")
)

vectorizer = joblib.load(
    resource_path("tfidf_vectorizer.pkl")
)


# ============================================================
# 3. COLORS
# ============================================================

BG_COLOR = "#07111f"
CARD_COLOR = "#101f34"
CARD_HOVER = "#142740"

INPUT_COLOR = "#07101d"

BORDER_COLOR = "#203653"
BORDER_ACTIVE = "#2f7cff"

TEXT_COLOR = "#f5f7fb"
SECONDARY_TEXT = "#8ea3bb"
MUTED_TEXT = "#5f748d"

BLUE = "#2563eb"
BLUE_LIGHT = "#4f8cff"
BLUE_DARK = "#1d4ed8"

GREEN = "#22c55e"
GREEN_LIGHT = "#4ade80"

RED = "#ef4444"
RED_LIGHT = "#f87171"

ORANGE = "#f59e0b"

WHITE = "#ffffff"

PROGRESS_BG = "#22364f"

CLEAR_COLOR = "#475569"
CLEAR_HOVER = "#64748b"


# ============================================================
# 4. APPLICATION STATE
# ============================================================

# Used to invalidate old animations when the user
# starts a new analysis or presses Clear.
animation_token = 0

# True while the application is performing analysis.
analyzing = False


# ============================================================
# 5. MACHINE LEARNING CLASSIFICATION
# ============================================================

def classify_message(message):

    # Convert the SMS into the same character TF-IDF
    # representation used during training.
    message_tfidf = vectorizer.transform(
        [message]
    )

    # Predict spam or ham.
    prediction = model.predict(
        message_tfidf
    )

    # Get class probabilities.
    probability = model.predict_proba(
        message_tfidf
    )

    # Class 1 is spam.
    #
    # Convert 0-1 probability into 0-100 percentage.
    spam_probability = (
        probability[0][1] * 100
    )

    return prediction[0], spam_probability


# ============================================================
# 6. EASING FUNCTION
# ============================================================
#
# Instead of moving at a constant speed, animations
# accelerate/decelerate naturally.
# ============================================================

def ease_out_cubic(t):

    return 1 - (1 - t) ** 3


# ============================================================
# 7. COLOR INTERPOLATION
# ============================================================
#
# Smoothly transitions between two colors.
# ============================================================

def interpolate_color(
    start_hex,
    end_hex,
    amount
):

    amount = max(
        0,
        min(1, amount)
    )

    start_hex = start_hex.lstrip("#")
    end_hex = end_hex.lstrip("#")

    start_rgb = tuple(
        int(
            start_hex[i:i + 2],
            16
        )
        for i in (0, 2, 4)
    )

    end_rgb = tuple(
        int(
            end_hex[i:i + 2],
            16
        )
        for i in (0, 2, 4)
    )

    result = tuple(
        round(
            start_rgb[i]
            + (
                end_rgb[i]
                - start_rgb[i]
            ) * amount
        )
        for i in range(3)
    )

    return "#{:02x}{:02x}{:02x}".format(
        *result
    )


# ============================================================
# 8. CONFIDENCE DESCRIPTION
# ============================================================

def get_confidence_text(probability):

    if probability >= 90:
        return "VERY HIGH SPAM CONFIDENCE"

    if probability >= 75:
        return "HIGH SPAM CONFIDENCE"

    if probability >= 50:
        return "LIKELY SPAM"

    if probability >= 25:
        return "POSSIBLY LEGITIMATE"

    if probability >= 10:
        return "LIKELY LEGITIMATE"

    return "VERY HIGH LEGITIMATE CONFIDENCE"


# ============================================================
# 9. CHARACTER COUNTER
# ============================================================

def update_character_count(event=None):

    message = message_box.get(
        "1.0",
        tk.END
    ).strip()

    char_count_label.config(
        text=f"Characters: {len(message)}"
    )


# ============================================================
# 10. INPUT BORDER ANIMATION
# ============================================================

def animate_input_border(
    current,
    target,
    token,
    step=0
):

    # Stop if this animation belongs to an old state.
    if token != animation_token:
        return

    if step >= 10:

        input_card.config(
            highlightbackground=target
        )

        return

    progress = step / 10

    color = interpolate_color(
        current,
        target,
        progress
    )

    input_card.config(
        highlightbackground=color
    )

    root.after(
        20,
        animate_input_border,
        current,
        target,
        token,
        step + 1
    )


def input_focus_in(event):

    animate_input_border(
        BORDER_COLOR,
        BORDER_ACTIVE,
        animation_token
    )


def input_focus_out(event):

    animate_input_border(
        BORDER_ACTIVE,
        BORDER_COLOR,
        animation_token
    )


# ============================================================
# 11. BUTTON HOVER ANIMATION
# ============================================================

def animate_button_color(
    button,
    start_color,
    end_color,
    step=0
):

    if step > 8:

        button.config(
            bg=end_color
        )

        return

    progress = step / 8

    color = interpolate_color(
        start_color,
        end_color,
        progress
    )

    button.config(
        bg=color
    )

    root.after(
        18,
        animate_button_color,
        button,
        start_color,
        end_color,
        step + 1
    )


def check_hover(event):

    if check_button["state"] == tk.DISABLED:
        return

    animate_button_color(
        check_button,
        BLUE,
        BLUE_LIGHT
    )


def check_leave(event):

    if check_button["state"] == tk.DISABLED:
        return

    animate_button_color(
        check_button,
        BLUE_LIGHT,
        BLUE
    )


def clear_hover(event):

    if clear_button["state"] == tk.DISABLED:
        return

    animate_button_color(
        clear_button,
        CLEAR_COLOR,
        CLEAR_HOVER
    )


def clear_leave(event):

    if clear_button["state"] == tk.DISABLED:
        return

    animate_button_color(
        clear_button,
        CLEAR_HOVER,
        CLEAR_COLOR
    )


# ============================================================
# 12. BUTTON PRESS ANIMATION
# ============================================================

def press_button(button):

    button.config(
        relief="sunken",
        bd=3
    )

    root.after(
        90,
        release_button,
        button
    )


def release_button(button):

    button.config(
        relief="flat",
        bd=1
    )


# ============================================================
# 13. STATUS DOT ANIMATION
# ============================================================

def animate_status_dot(
    token,
    radius=4,
    direction=1
):

    if token != animation_token:
        return

    if not analyzing:
        return

    radius += direction * 0.8

    if radius >= 7:
        direction = -1

    if radius <= 4:
        direction = 1

    status_canvas.delete(
        "status_dot"
    )

    status_canvas.create_oval(
        10 - radius,
        10 - radius,
        10 + radius,
        10 + radius,
        fill=BLUE_LIGHT,
        outline="",
        tags="status_dot"
    )

    root.after(
        70,
        animate_status_dot,
        token,
        radius,
        direction
    )


# ============================================================
# 14. DRAW ANALYSIS PIPELINE
# ============================================================
#
# Idle:
#
# RED ───────── RED ───────── RED
#
# During analysis:
#
# GREEN ━━━━━ BLUE ●━━━━ RED ─── RED
#
# The blue dot travels along the line.
#
# Completed:
#
# GREEN ━━━━━ GREEN ━━━━━ GREEN
# ============================================================

def draw_pipeline(
    progress=0,
    completed=False
):

    pipeline_canvas.delete(
        "all"
    )

    positions = [
        70,
        250,
        430
    ]

    center_y = 25

    # --------------------------------------------------------
    # BASE TRACK
    # --------------------------------------------------------

    pipeline_canvas.create_line(
        positions[0],
        center_y,
        positions[-1],
        center_y,
        fill=RED,
        width=4
    )

    # --------------------------------------------------------
    # GREEN COMPLETED SECTION
    # --------------------------------------------------------

    if completed:

        green_end = positions[-1]

    else:

        green_end = (
            positions[0]
            + (
                positions[-1]
                - positions[0]
            )
            * (progress / 100)
        )

    if green_end > positions[0]:

        pipeline_canvas.create_line(
            positions[0],
            center_y,
            green_end,
            center_y,
            fill=GREEN,
            width=5
        )

    # --------------------------------------------------------
    # MOVING BLUE SCANNER
    # --------------------------------------------------------

    if not completed and analyzing:

        scanner_x = (
            positions[0]
            + (
                positions[-1]
                - positions[0]
            )
            * (progress / 100)
        )

        # Scanner glow.
        pipeline_canvas.create_oval(
            scanner_x - 12,
            center_y - 12,
            scanner_x + 12,
            center_y + 12,
            fill="#16345c",
            outline="",
            tags="scanner"
        )

        # Scanner dot.
        pipeline_canvas.create_oval(
            scanner_x - 6,
            center_y - 6,
            scanner_x + 6,
            center_y + 6,
            fill=BLUE_LIGHT,
            outline=WHITE,
            width=1,
            tags="scanner"
        )

    # --------------------------------------------------------
    # THREE NODES
    # --------------------------------------------------------

    for index, position in enumerate(positions):

        if completed:

            node_color = GREEN

        else:

            node_progress = index * 50

            if progress >= node_progress + 15:

                node_color = GREEN

            else:

                node_color = RED

        # Outer ring.
        pipeline_canvas.create_oval(
            position - 11,
            center_y - 11,
            position + 11,
            center_y + 11,
            fill=CARD_COLOR,
            outline=node_color,
            width=3
        )

        # Inner dot.
        pipeline_canvas.create_oval(
            position - 6,
            center_y - 6,
            position + 6,
            center_y + 6,
            fill=node_color,
            outline=""
        )

    # --------------------------------------------------------
    # LABELS
    # --------------------------------------------------------

    labels = [
        "INPUT",
        "VECTORIZING",
        "CLASSIFYING"
    ]

    for position, label in zip(
        positions,
        labels
    ):

        pipeline_canvas.create_text(
            position,
            center_y + 27,
            text=label,
            fill=SECONDARY_TEXT,
            font=("Arial", 8, "bold")
        )


# ============================================================
# 15. PIPELINE ANIMATION
# ============================================================

def animate_pipeline(
    token,
    frame=0,
    total_frames=100
):

    if token != animation_token:
        return

    if not analyzing:
        return

    if frame > total_frames:
        return

    progress = (
        frame / total_frames
    ) * 100

    eased_progress = (
        ease_out_cubic(
            progress / 100
        ) * 100
    )

    draw_pipeline(
        eased_progress
    )

    root.after(
        20,
        animate_pipeline,
        token,
        frame + 1,
        total_frames
    )


# ============================================================
# 16. ANALYSIS TEXT ANIMATION
# ============================================================

def animate_analyzing_text(
    token,
    dot_count=0
):

    if token != animation_token:
        return

    if not analyzing:
        return

    dots = "." * dot_count

    analyzing_label.config(
        text=f"SECURITY ANALYSIS{dots}"
    )

    dot_count = (
        dot_count + 1
    ) % 4

    root.after(
        300,
        animate_analyzing_text,
        token,
        dot_count
    )


# ============================================================
# 17. ANALYSIS PROGRESS BAR
# ============================================================

def draw_analysis_progress(
    percentage
):

    percentage = max(
        0,
        min(100, percentage)
    )

    width = 440
    height = 6

    filled = int(
        width
        * (percentage / 100)
    )

    analysis_progress_canvas.delete(
        "all"
    )

    # Empty track.
    analysis_progress_canvas.create_rectangle(
        0,
        0,
        width,
        height,
        fill=PROGRESS_BG,
        outline=""
    )

    # Filled progress.
    if filled > 0:

        analysis_progress_canvas.create_rectangle(
            0,
            0,
            filled,
            height,
            fill=BLUE_LIGHT,
            outline=""
        )


def animate_analysis_progress(
    token,
    frame=0,
    total_frames=100
):

    if token != animation_token:
        return

    if not analyzing:
        return

    if frame > total_frames:
        return

    progress = (
        frame / total_frames
    ) * 100

    eased = (
        ease_out_cubic(
            progress / 100
        ) * 100
    )

    draw_analysis_progress(
        eased
    )

    root.after(
        20,
        animate_analysis_progress,
        token,
        frame + 1,
        total_frames
    )


# ============================================================
# 18. CONFIDENCE BAR
# ============================================================

def draw_confidence_bar(
    value,
    color
):

    value = max(
        0,
        min(100, value)
    )

    width = 440
    height = 12

    filled_width = int(
        width
        * (value / 100)
    )

    confidence_canvas.delete(
        "all"
    )

    # Empty background.
    confidence_canvas.create_rectangle(
        0,
        0,
        width,
        height,
        fill=PROGRESS_BG,
        outline=""
    )

    # Probability fill.
    confidence_canvas.create_rectangle(
        0,
        0,
        filled_width,
        height,
        fill=color,
        outline=""
    )

    # Leading highlight.
    if filled_width > 8:

        confidence_canvas.create_line(
            filled_width - 3,
            1,
            filled_width - 3,
            height - 1,
            fill=WHITE,
            width=2
        )


# ============================================================
# 19. CONFIDENCE BAR ANIMATION
# ============================================================

def animate_confidence_bar(
    start,
    target,
    color,
    token,
    frame=0,
    total_frames=50
):

    if token != animation_token:
        return

    if frame >= total_frames:

        draw_confidence_bar(
            target,
            color
        )

        return

    progress = (
        frame / total_frames
    )

    eased = ease_out_cubic(
        progress
    )

    current = (
        start
        + (
            target - start
        )
        * eased
    )

    draw_confidence_bar(
        current,
        color
    )

    root.after(
        16,
        animate_confidence_bar,
        start,
        target,
        color,
        token,
        frame + 1,
        total_frames
    )


# ============================================================
# 20. NUMERICAL PROBABILITY COUNT-UP
# ============================================================

def animate_probability(
    target,
    token,
    frame=0,
    total_frames=50
):

    if token != animation_token:
        return

    if frame >= total_frames:

        probability_label.config(
            text=(
                f"SPAM PROBABILITY  •  "
                f"{target:.2f}%"
            )
        )

        return

    progress = (
        frame / total_frames
    )

    eased = ease_out_cubic(
        progress
    )

    current = (
        target
        * eased
    )

    probability_label.config(
        text=(
            f"SPAM PROBABILITY  •  "
            f"{current:.2f}%"
        )
    )

    root.after(
        16,
        animate_probability,
        target,
        token,
        frame + 1,
        total_frames
    )


# ============================================================
# 21. RESULT TEXT REVEAL
# ============================================================

def reveal_result_text(
    text,
    color,
    token,
    index=0
):

    if token != animation_token:
        return

    if index > len(text):
        return

    result_label.config(
        text=text[:index],
        fg=color
    )

    root.after(
        22,
        reveal_result_text,
        text,
        color,
        token,
        index + 1
    )


# ============================================================
# 22. RESULT GLOW
# ============================================================

def animate_result_glow(
    color,
    token,
    frame=0
):

    if token != animation_token:
        return

    if frame >= 8:

        result_label.config(
            fg=color
        )

        return

    if frame % 2 == 0:

        result_label.config(
            fg=WHITE
        )

    else:

        result_label.config(
            fg=color
        )

    root.after(
        90,
        animate_result_glow,
        color,
        token,
        frame + 1
    )


# ============================================================
# 23. RESULT CARD PULSE
# ============================================================

def set_result_card_background(
    color
):

    result_card.config(
        bg=color
    )

    result_title.config(
        bg=color
    )

    result_label.config(
        bg=color
    )

    probability_label.config(
        bg=color
    )

    confidence_label.config(
        bg=color
    )

    confidence_canvas.config(
        bg=color
    )

    pipeline_canvas.config(
        bg=color
    )

    analysis_progress_canvas.config(
        bg=color
    )

    analyzing_label.config(
        bg=color
    )


def reset_result_card_background():

    set_result_card_background(
        CARD_COLOR
    )


def animate_result_card(
    token,
    frame=0,
    total_frames=14
):

    if token != animation_token:
        return

    if frame >= total_frames:

        reset_result_card_background()

        return

    if frame <= total_frames / 2:

        amount = (
            frame
            / (total_frames / 2)
        )

    else:

        amount = (
            (
                total_frames
                - frame
            )
            / (total_frames / 2)
        )

    color = interpolate_color(
        CARD_COLOR,
        CARD_HOVER,
        amount * 0.5
    )

    set_result_card_background(
        color
    )

    root.after(
        35,
        animate_result_card,
        token,
        frame + 1,
        total_frames
    )


# ============================================================
# 24. CHECK MESSAGE
# ============================================================

def check_message():

    global analyzing
    global animation_token

    message = message_box.get(
        "1.0",
        tk.END
    ).strip()

    # --------------------------------------------------------
    # EMPTY MESSAGE
    # --------------------------------------------------------

    if message == "":

        result_label.config(
            text="PLEASE ENTER A MESSAGE",
            fg=ORANGE
        )

        probability_label.config(
            text=""
        )

        confidence_label.config(
            text=""
        )

        confidence_canvas.delete(
            "all"
        )

        analysis_progress_canvas.delete(
            "all"
        )

        analyzing_label.config(
            text=""
        )

        status_text_label.config(
            text="WAITING FOR MESSAGE",
            fg=ORANGE
        )

        # Idle state:
        # all pipeline sections are red.
        draw_pipeline(
            0
        )

        return

    # --------------------------------------------------------
    # PREVENT DOUBLE PROCESSING
    # --------------------------------------------------------

    if analyzing:
        return

    # Start a new animation session.
    animation_token += 1

    current_token = animation_token

    analyzing = True

    # Button press animation.
    press_button(
        check_button
    )

    # Disable controls.
    check_button.config(
        state=tk.DISABLED
    )

    clear_button.config(
        state=tk.DISABLED
    )

    # Clear old output.
    result_label.config(
        text="",
        fg=SECONDARY_TEXT
    )

    probability_label.config(
        text=""
    )

    confidence_label.config(
        text=""
    )

    confidence_canvas.delete(
        "all"
    )

    # Start pipeline at red 0%.
    draw_pipeline(
        0
    )

    # Start progress at zero.
    draw_analysis_progress(
        0
    )

    # Update status.
    status_text_label.config(
        text="SECURITY ANALYSIS",
        fg=BLUE_LIGHT
    )

    # Start pipeline scanner.
    animate_pipeline(
        current_token
    )

    # Start analysis progress bar.
    animate_analysis_progress(
        current_token
    )

    # Start status dot animation.
    animate_status_dot(
        current_token
    )

    # Start "SECURITY ANALYSIS..." text.
    animate_analyzing_text(
        current_token
    )

    # Give the visual sequence time to play.
    root.after(
        2100,
        perform_prediction,
        message,
        current_token
    )


# ============================================================
# 25. PERFORM ACTUAL PREDICTION
# ============================================================

def perform_prediction(
    message,
    token
):

    global analyzing

    # Ignore old scheduled predictions.
    if token != animation_token:
        return

    # Run the trained model.
    prediction, spam_probability = classify_message(
        message
    )

    analyzing = False

    # Re-enable buttons.
    check_button.config(
        state=tk.NORMAL,
        bg=BLUE
    )

    clear_button.config(
        state=tk.NORMAL,
        bg=CLEAR_COLOR
    )

    # --------------------------------------------------------
    # DETERMINE RESULT
    # --------------------------------------------------------

    if prediction == "spam":

        result_color = RED_LIGHT

        result_text = "🚨 SPAM MESSAGE"

        status_text = "THREAT DETECTED"

    else:

        result_color = GREEN_LIGHT

        result_text = "✅ LEGITIMATE MESSAGE"

        status_text = "MESSAGE CLEARED"

    # --------------------------------------------------------
    # STATUS
    # --------------------------------------------------------

    status_text_label.config(
        text=status_text,
        fg=result_color
    )

    # --------------------------------------------------------
    # ANALYSIS COMPLETE
    # --------------------------------------------------------

    draw_analysis_progress(
        100
    )

    # Entire pipeline becomes green.
    draw_pipeline(
        100,
        completed=True
    )

    # --------------------------------------------------------
    # RESULT TEXT
    # --------------------------------------------------------

    reveal_result_text(
        result_text,
        result_color,
        token
    )

    # --------------------------------------------------------
    # RESULT GLOW
    # --------------------------------------------------------

    animate_result_glow(
        result_color,
        token
    )

    # --------------------------------------------------------
    # RESULT CARD PULSE
    # --------------------------------------------------------

    animate_result_card(
        token
    )

    # --------------------------------------------------------
    # PROBABILITY COUNT-UP
    # --------------------------------------------------------

    animate_probability(
        spam_probability,
        token
    )

    # --------------------------------------------------------
    # SPAM PROBABILITY BAR
    # --------------------------------------------------------

    animate_confidence_bar(
        0,
        spam_probability,
        result_color,
        token
    )

    # --------------------------------------------------------
    # CONFIDENCE DESCRIPTION
    # --------------------------------------------------------

    root.after(
        400,
        lambda: confidence_label.config(
            text=get_confidence_text(
                spam_probability
            )
        )
    )


# ============================================================
# 26. CLEAR MESSAGE
# ============================================================

def clear_message():

    global analyzing
    global animation_token

    # Invalidate all old animations.
    animation_token += 1

    analyzing = False

    # Press animation.
    press_button(
        clear_button
    )

    # Clear text.
    message_box.delete(
        "1.0",
        tk.END
    )

    # Reset character counter.
    char_count_label.config(
        text="Characters: 0"
    )

    # Reset output.
    result_label.config(
        text="Enter a message and click Check Message",
        fg=SECONDARY_TEXT
    )

    probability_label.config(
        text=""
    )

    confidence_label.config(
        text=""
    )

    analyzing_label.config(
        text=""
    )

    confidence_canvas.delete(
        "all"
    )

    analysis_progress_canvas.delete(
        "all"
    )

    # Reset pipeline to all-red idle state.
    draw_pipeline(
        0
    )

    # Reset status.
    status_text_label.config(
        text="SYSTEM READY",
        fg=GREEN_LIGHT
    )

    # Reset result card.
    reset_result_card_background()

    # Focus input.
    message_box.focus_set()


# ============================================================
# 27. KEYBOARD SHORTCUTS
# ============================================================

def keyboard_check(event):

    check_message()

    return "break"


def keyboard_clear(event):

    clear_message()

    return "break"


# ============================================================
# 28. MAIN WINDOW
# ============================================================

root = tk.Tk()

root.title(
    "SMS Spam Detector"
)

root.geometry(
    "700x760"
)

root.configure(
    bg=BG_COLOR
)

root.resizable(
    False,
    False
)


# ============================================================
# 29. HEADER
# ============================================================

header_frame = tk.Frame(
    root,
    bg=BG_COLOR
)

header_frame.pack(
    pady=(18, 7)
)


title_label = tk.Label(
    header_frame,
    text="SMS SPAM DETECTOR",
    font=("Arial", 23, "bold"),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)

title_label.pack()


subtitle_label = tk.Label(
    header_frame,
    text="INTELLIGENT MESSAGE SECURITY",
    font=("Arial", 9, "bold"),
    bg=BG_COLOR,
    fg=BLUE_LIGHT
)

subtitle_label.pack(
    pady=3
)


# ============================================================
# 30. STATUS AREA
# ============================================================

status_frame = tk.Frame(
    header_frame,
    bg=BG_COLOR
)

status_frame.pack(
    pady=3
)


status_canvas = tk.Canvas(
    status_frame,
    width=20,
    height=20,
    bg=BG_COLOR,
    highlightthickness=0
)

status_canvas.pack(
    side=tk.LEFT
)

status_canvas.create_oval(
    6,
    6,
    14,
    14,
    fill=GREEN,
    outline="",
    tags="status_dot"
)


status_text_label = tk.Label(
    status_frame,
    text="SYSTEM READY",
    font=("Arial", 9, "bold"),
    bg=BG_COLOR,
    fg=GREEN_LIGHT
)

status_text_label.pack(
    side=tk.LEFT,
    padx=3
)


# ============================================================
# 31. INPUT CARD
# ============================================================

input_card = tk.Frame(
    root,
    bg=CARD_COLOR,
    padx=20,
    pady=15,
    highlightbackground=BORDER_COLOR,
    highlightthickness=1
)

input_card.pack(
    padx=35,
    fill="x"
)


input_title = tk.Label(
    input_card,
    text="MESSAGE INPUT",
    font=("Arial", 10, "bold"),
    bg=CARD_COLOR,
    fg=SECONDARY_TEXT
)

input_title.pack(
    anchor="w"
)


# ============================================================
# 32. MESSAGE FRAME
# ============================================================

message_frame = tk.Frame(
    input_card,
    bg=CARD_COLOR
)

message_frame.pack(
    pady=8
)


message_box = tk.Text(
    message_frame,
    height=7,
    width=67,
    font=("Arial", 11),
    wrap="word",
    bg=INPUT_COLOR,
    fg=TEXT_COLOR,
    insertbackground=BLUE_LIGHT,
    selectbackground=BLUE,
    relief="flat",
    padx=10,
    pady=10
)

message_box.pack(
    side=tk.LEFT
)


# ============================================================
# 33. SCROLLBAR
# ============================================================

scrollbar = tk.Scrollbar(
    message_frame,
    command=message_box.yview
)

scrollbar.pack(
    side=tk.RIGHT,
    fill=tk.Y
)

message_box.config(
    yscrollcommand=scrollbar.set
)


# ============================================================
# 34. CHARACTER COUNTER
# ============================================================

char_count_label = tk.Label(
    input_card,
    text="Characters: 0",
    font=("Arial", 8),
    bg=CARD_COLOR,
    fg=MUTED_TEXT
)

char_count_label.pack(
    anchor="e"
)


message_box.bind(
    "<KeyRelease>",
    update_character_count
)

message_box.bind(
    "<FocusIn>",
    input_focus_in
)

message_box.bind(
    "<FocusOut>",
    input_focus_out
)


# ============================================================
# 35. BUTTON FRAME
# ============================================================

button_frame = tk.Frame(
    root,
    bg=BG_COLOR
)

button_frame.pack(
    pady=12
)


# ============================================================
# 36. CHECK BUTTON
# ============================================================

check_button = tk.Button(
    button_frame,
    text="CHECK MESSAGE",
    command=check_message,
    font=("Arial", 10, "bold"),
    width=19,
    bg=BLUE,
    fg=WHITE,
    activebackground=BLUE_DARK,
    activeforeground=WHITE,
    relief="flat",
    bd=1,
    cursor="hand2",
    padx=12,
    pady=8
)

check_button.pack(
    side=tk.LEFT,
    padx=6
)

check_button.bind(
    "<Enter>",
    check_hover
)

check_button.bind(
    "<Leave>",
    check_leave
)


# ============================================================
# 37. CLEAR BUTTON
# ============================================================

clear_button = tk.Button(
    button_frame,
    text="CLEAR",
    command=clear_message,
    font=("Arial", 10, "bold"),
    width=10,
    bg=CLEAR_COLOR,
    fg=WHITE,
    activebackground=CLEAR_HOVER,
    activeforeground=WHITE,
    relief="flat",
    bd=1,
    cursor="hand2",
    padx=12,
    pady=8
)

clear_button.pack(
    side=tk.LEFT,
    padx=6
)

clear_button.bind(
    "<Enter>",
    clear_hover
)

clear_button.bind(
    "<Leave>",
    clear_leave
)


# ============================================================
# 38. RESULT CARD
# ============================================================

result_card = tk.Frame(
    root,
    bg=CARD_COLOR,
    padx=20,
    pady=13,
    highlightbackground=BORDER_COLOR,
    highlightthickness=1
)

result_card.pack(
    padx=35,
    pady=(0, 8),
    fill="x"
)


# ============================================================
# 39. RESULT TITLE
# ============================================================

result_title = tk.Label(
    result_card,
    text="ANALYSIS RESULT",
    font=("Arial", 10, "bold"),
    bg=CARD_COLOR,
    fg=SECONDARY_TEXT
)

result_title.pack()


# ============================================================
# 40. RESULT LABEL
# ============================================================

result_label = tk.Label(
    result_card,
    text="Enter a message and click Check Message",
    font=("Arial", 15, "bold"),
    bg=CARD_COLOR,
    fg=SECONDARY_TEXT
)

result_label.pack(
    pady=(8, 4)
)


# ============================================================
# 41. PROBABILITY LABEL
# ============================================================

probability_label = tk.Label(
    result_card,
    text="",
    font=("Arial", 10, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR
)

probability_label.pack(
    pady=3
)


# ============================================================
# 42. SPAM PROBABILITY BAR
# ============================================================

confidence_canvas = tk.Canvas(
    result_card,
    width=440,
    height=12,
    bg=CARD_COLOR,
    highlightthickness=0
)

confidence_canvas.pack(
    pady=5
)


# ============================================================
# 43. CONFIDENCE DESCRIPTION
# ============================================================

confidence_label = tk.Label(
    result_card,
    text="",
    font=("Arial", 8, "bold"),
    bg=CARD_COLOR,
    fg=SECONDARY_TEXT
)

confidence_label.pack(
    pady=3
)


# ============================================================
# 44. PIPELINE
# ============================================================

pipeline_canvas = tk.Canvas(
    result_card,
    width=500,
    height=70,
    bg=CARD_COLOR,
    highlightthickness=0
)

pipeline_canvas.pack(
    pady=(3, 0)
)


# Initial state:
# No message = everything is RED.
draw_pipeline(
    0
)


# ============================================================
# 45. ANALYSIS PROGRESS BAR
# ============================================================

analysis_progress_canvas = tk.Canvas(
    result_card,
    width=440,
    height=6,
    bg=CARD_COLOR,
    highlightthickness=0
)

analysis_progress_canvas.pack(
    pady=(3, 2)
)


# ============================================================
# 46. ANALYZING LABEL
# ============================================================

analyzing_label = tk.Label(
    result_card,
    text="",
    font=("Arial", 8, "bold"),
    bg=CARD_COLOR,
    fg=BLUE_LIGHT
)

analyzing_label.pack(
    pady=1
)


# ============================================================
# 47. MODEL INFORMATION
# ============================================================

info_label = tk.Label(
    root,
    text=(
        "LOGISTIC REGRESSION   •   "
        "CHARACTER TF-IDF (3–5)   •   "
        "6,156 TRAINING MESSAGES"
    ),
    font=("Arial", 7, "bold"),
    bg=BG_COLOR,
    fg=MUTED_TEXT
)

info_label.pack(
    pady=(2, 1)
)


# ============================================================
# 48. DEVELOPER CREDIT
# ============================================================

developer_label = tk.Label(
    root,
    text="Developed by Raunak Jaiswal",
    font=("Arial", 8, "bold"),
    bg=BG_COLOR,
    fg=SECONDARY_TEXT
)

developer_label.pack(
    pady=(2, 2)
)


# ============================================================
# 49. KEYBOARD SHORTCUTS
# ============================================================

shortcut_label = tk.Label(
    root,
    text="CTRL + ENTER  →  CHECK     •     ESC  →  CLEAR",
    font=("Arial", 7),
    bg=BG_COLOR,
    fg=MUTED_TEXT
)

shortcut_label.pack(
    pady=1
)


# ============================================================
# 50. KEYBOARD BINDINGS
# ============================================================

root.bind(
    "<Control-Return>",
    keyboard_check
)

root.bind(
    "<Escape>",
    keyboard_clear
)


# ============================================================
# 51. INITIAL FOCUS
# ============================================================

message_box.focus_set()


# ============================================================
# 52. START APPLICATION
# ============================================================

root.mainloop()