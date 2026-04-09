import streamlit as st
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="Anime Inspired Animations", layout="wide")

st.title("Anime Ability Animations in Plotly")

animation_choice = st.selectbox(
    "Choose an animation",
    [
        "Rotating 3D Helix",
        "Moving Sine Wave",
        "Bouncing Ball",
        "The World: Time Stop (JoJo)",
        "Hollow Purple (JJK)",
    ],
)

num_frames = 60


def rotating_3d_helix():
    t = np.linspace(0, 8 * np.pi, 200)
    x = np.cos(t)
    y = np.sin(t)
    z = np.linspace(-2, 2, 200)

    frames = []
    for i in range(num_frames):
        angle = 2 * np.pi * i / num_frames
        x_rot = x * np.cos(angle) - y * np.sin(angle)
        y_rot = x * np.sin(angle) + y * np.cos(angle)

        frames.append(
            go.Frame(
                data=[
                    go.Scatter3d(
                        x=x_rot,
                        y=y_rot,
                        z=z,
                        mode="lines",
                    )
                ],
                name=str(i),
            )
        )

    fig = go.Figure(
        data=[
            go.Scatter3d(
                x=x,
                y=y,
                z=z,
                mode="lines",
            )
        ],
        frames=frames,
    )

    fig.update_layout(
        title="Rotating 3D Helix",
        scene=dict(
            xaxis=dict(range=[-1.5, 1.5]),
            yaxis=dict(range=[-1.5, 1.5]),
            zaxis=dict(range=[-2.5, 2.5]),
            aspectmode="cube",
        ),
        updatemenus=[
            {
                "type": "buttons",
                "buttons": [
                    {
                        "label": "Play",
                        "method": "animate",
                        "args": [
                            None,
                            {
                                "frame": {"duration": 50, "redraw": True},
                                "fromcurrent": True,
                            },
                        ],
                    },
                    {
                        "label": "Pause",
                        "method": "animate",
                        "args": [
                            [None],
                            {
                                "frame": {"duration": 0, "redraw": False},
                                "mode": "immediate",
                            },
                        ],
                    },
                ],
            }
        ],
        margin=dict(l=0, r=0, t=50, b=0),
    )
    return fig


def moving_sine_wave():
    x = np.linspace(0, 4 * np.pi, 300)

    frames = []
    for i in range(num_frames):
        phase = 2 * np.pi * i / num_frames
        y = np.sin(x + phase)

        frames.append(
            go.Frame(
                data=[
                    go.Scatter(
                        x=x,
                        y=y,
                        mode="lines",
                    )
                ],
                name=str(i),
            )
        )

    fig = go.Figure(
        data=[
            go.Scatter(
                x=x,
                y=np.sin(x),
                mode="lines",
            )
        ],
        frames=frames,
    )

    fig.update_layout(
        title="Moving Sine Wave",
        xaxis=dict(range=[0, 4 * np.pi]),
        yaxis=dict(range=[-1.5, 1.5]),
        updatemenus=[
            {
                "type": "buttons",
                "buttons": [
                    {
                        "label": "Play",
                        "method": "animate",
                        "args": [
                            None,
                            {
                                "frame": {"duration": 50, "redraw": True},
                                "fromcurrent": True,
                            },
                        ],
                    },
                    {
                        "label": "Pause",
                        "method": "animate",
                        "args": [
                            [None],
                            {
                                "frame": {"duration": 0, "redraw": False},
                                "mode": "immediate",
                            },
                        ],
                    },
                ],
            }
        ],
        margin=dict(l=0, r=0, t=50, b=0),
    )
    return fig


def bouncing_ball():
    x_positions = np.linspace(0, 10, num_frames)
    y_positions = np.abs(np.sin(np.linspace(0, 3 * np.pi, num_frames))) * 5

    frames = []
    for i in range(num_frames):
        frames.append(
            go.Frame(
                data=[
                    go.Scatter(
                        x=[x_positions[i]],
                        y=[y_positions[i]],
                        mode="markers",
                        marker=dict(size=20),
                    )
                ],
                name=str(i),
            )
        )

    fig = go.Figure(
        data=[
            go.Scatter(
                x=[x_positions[0]],
                y=[y_positions[0]],
                mode="markers",
                marker=dict(size=20),
            )
        ],
        frames=frames,
    )

    fig.update_layout(
        title="Bouncing Ball",
        xaxis=dict(range=[0, 10]),
        yaxis=dict(range=[0, 6]),
        updatemenus=[
            {
                "type": "buttons",
                "buttons": [
                    {
                        "label": "Play",
                        "method": "animate",
                        "args": [
                            None,
                            {
                                "frame": {"duration": 60, "redraw": True},
                                "fromcurrent": True,
                            },
                        ],
                    },
                    {
                        "label": "Pause",
                        "method": "animate",
                        "args": [
                            [None],
                            {
                                "frame": {"duration": 0, "redraw": False},
                                "mode": "immediate",
                            },
                        ],
                    },
                ],
            }
        ],
        margin=dict(l=0, r=0, t=50, b=0),
    )
    return fig


def the_world_time_stop():
    theta = np.linspace(0, 2 * np.pi, 100)
    phi = np.linspace(0, np.pi, 100)
    tm_grid = np.linspace(-5, 5, 20)
    
    frames = []
    for i in range(num_frames):
        # 1. The expanding spherical 'Time Stop' barrier (Inverted colors style)
        if i < num_frames // 2:
            radius = 6 * (i / (num_frames // 2))
        else:
            radius = 6 # Barrier holds at max size
            
        x_sph = radius * np.outer(np.cos(theta), np.sin(phi))
        y_sph = radius * np.outer(np.sin(theta), np.sin(phi))
        z_sph = radius * np.outer(np.ones(np.size(theta)), np.cos(phi))

        barrier_surface = go.Surface(
            x=x_sph, y=y_sph, z=z_sph,
            colorscale=[[0, 'cyan'], [1, 'yellow']], # High contrast JoJo style
            opacity=0.3, showscale=False, name="Barrier"
        )

        # 2. The distorted timeline grid
        distort_factor = 0.5 * np.sin(4 * np.pi * i / num_frames)
        grid_lines = []
        for x_g in tm_grid:
            y_g = tm_grid
            z_distort = distort_factor * np.sin(x_g) * np.cos(y_g)
            grid_lines.append(
                go.Scatter3d(x=[x_g]*len(y_g), y=y_g, z=z_distort, mode='lines', line=dict(color='lime', width=1))
            )

        frames.append(go.Frame(data=[barrier_surface] + grid_lines, name=str(i)))

    # Initial plot state
    fig = go.Figure(data=frames[0].data, frames=frames)

    fig.update_layout(
        title="The World: Time Stop (Inverted Reality Style)",
        scene=dict(
            xaxis=dict(range=[-6, 6], backgroundcolor="black", color="white", gridcolor="gray"),
            yaxis=dict(range=[-6, 6], backgroundcolor="black", color="white", gridcolor="gray"),
            zaxis=dict(range=[-3, 3], backgroundcolor="black", color="white", gridcolor="gray"),
            aspectmode="manual", aspectratio=dict(x=1, y=1, z=0.5)
        ),
        paper_bgcolor="black", plot_bgcolor="black", # Bold dark style
        updatemenus=[{
            "type": "buttons", "buttons": [
                {"label": "ZA WARUDO", "method": "animate", "args": [None, {"frame": {"duration": 40, "redraw": True}}]},
                {"label": "Pause", "method": "animate", "args": [[None], {"frame": {"duration": 0}}]}
            ]
        }]
    )
    return fig


def hollow_purple_dm():
    u = np.linspace(0, 2 * np.pi, 100)
    v = np.linspace(-3, 3, 100)
    U, V = np.meshgrid(u, v)
    
    frames = []
    for i in range(num_frames):
        # Progression: Collision -> Singularity -> Explosion
        time_factor = i / num_frames
        
        if i < num_frames // 3:
            # Stage 1: Red (Cursed Reversal) and Blue (Lapse) Approaching
            dist = 5 * (1 - (i / (num_frames // 3)))
            
            blue_orb = go.Scatter3d(x=[dist], y=[0], z=[0], mode='markers', marker=dict(size=20, color='blue', opacity=0.8))
            red_orb = go.Scatter3d(x=[-dist], y=[0], z=[0], mode='markers', marker=dict(size=20, color='red', opacity=0.8))
            data_step = [blue_orb, red_orb]
            title_step = "Lapse Blue & Reversal Red Approaching"
            
        elif i < 2 * num_frames // 3:
            # Stage 2: Hollow Purple Singularity Forms (Unstable torus/hyperboloid)
            # k parameter changes shape complexity, simulating unstable energy
            k = 1 + 5 * (i - num_frames // 3) / (num_frames // 3)
            radius = 1 + 0.2 * np.sin(k * U)
            
            x_purp = radius * np.cos(U)
            y_purp = radius * np.sin(U)
            z_purp = V * 0.5 * np.sin(k + U)
            
            hollow_purple = go.Surface(
                x=x_purp, y=y_purp, z=z_purp,
                colorscale=[[0, 'blue'], [0.5, 'purple'], [1, 'red']], # The core colors
                showscale=False, opacity=0.9
            )
            data_step = [hollow_purple]
            title_step = "Imaginary Technique: Hollow Purple Formation"
        else:
            # Stage 3: The Void Explosion (Rapid Expansion)
            exp_factor = 10 * (i - 2 * num_frames // 3) / (num_frames // 3)
            x_exp = (1 + exp_factor) * np.cos(U)
            y_exp = (1 + exp_factor) * np.sin(U)
            z_exp = V * (1 + 0.1 * exp_factor)
            
            explosion = go.Surface(
                x=x_exp, y=y_exp, z=z_exp,
                colorscale=[[0, 'purple'], [1, 'black']], # Dark, destructive energy
                showscale=False, opacity=0.5
            )
            data_step = [explosion]
            title_step = "Hollow Purple: Deleting Reality"

        frames.append(go.Frame(data=data_step, name=str(i), layout=go.Layout(title=title_step)))

    fig = go.Figure(data=frames[0].data, frames=frames)

    fig.update_layout(
        title="Imaginary Technique: Hollow Purple (JJK Inspired)",
        scene=dict(
            xaxis=dict(range=[-10, 10], visible=False),
            yaxis=dict(range=[-10, 10], visible=False),
            zaxis=dict(range=[-5, 5], visible=False),
            bgcolor="black" # JJK dark/serious tone
        ),
        paper_bgcolor="black", plot_bgcolor="black", font=dict(color="white"),
        updatemenus=[{
            "type": "buttons", "buttons": [
                {"label": "🤞 Hollow Purple", "method": "animate", "args": [None, {"frame": {"duration": 50, "redraw": True}, "fromcurrent": True}]},
                {"label": "Pause", "method": "animate", "args": [[None], {"frame": {"duration": 0}}]}
            ]
        }]
    )
    return fig


if animation_choice == "Rotating 3D Helix":
    fig = rotating_3d_helix()
elif animation_choice == "Moving Sine Wave":
    fig = moving_sine_wave()
elif animation_choice == "The World: Time Stop (JoJo)":
    fig = the_world_time_stop()
elif animation_choice == "Hollow Purple (JJK)":
    fig = hollow_purple_dm()
else:
    fig = bouncing_ball()

st.plotly_chart(fig, use_container_width=True)