def apply_dark_theme(fig):
    """
    Applies the global Setu AI dark theme to a Plotly figure.
    """
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#141B2D",
        plot_bgcolor="#141B2D",
        font=dict(color="#E6E9F0"),
        xaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", zerolinecolor="rgba(255,255,255,0.08)"),
        yaxis=dict(showgrid=True, gridcolor="rgba(255,255,255,0.08)", zerolinecolor="rgba(255,255,255,0.08)"),
        hoverlabel=dict(bgcolor="#0B1120", font_color="#E6E9F0", bordercolor="rgba(255,255,255,0.1)")
    )
    return fig
