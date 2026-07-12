import plotly.express as px
import plotly.graph_objects as go


COLOR_SEQUENCE = [
    "#7C3AED",
    "#A855F7",
    "#C084FC",
    "#8B5CF6",
    "#6366F1",
    "#3B82F6",
]


def apply_layout(fig, title):

    fig.update_layout(

        title=title,

        template="plotly_dark",

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        font=dict(

            family="Inter",

            color="white",

            size=14

        ),

        margin=dict(

            l=20,

            r=20,

            t=60,

            b=20

        ),

        legend=dict(

            orientation="h",

            y=1.08

        ),

        hovermode="x unified",

        height=420

    )

    return fig


def line_chart(df, x, y, title):

    fig = px.line(

        df,

        x=x,

        y=y,

        color_discrete_sequence=[COLOR_SEQUENCE[0]]

    )

    return apply_layout(fig, title)


def area_chart(df, x, y, title):

    fig = px.area(

        df,

        x=x,

        y=y,

        color_discrete_sequence=[COLOR_SEQUENCE[1]]

    )

    return apply_layout(fig, title)


def bar_chart(df, x, y, title):

    fig = px.bar(

        df,

        x=x,

        y=y,

        color=y,

        color_continuous_scale="Purples"

    )

    return apply_layout(fig, title)


def horizontal_bar(df, x, y, title):

    fig = px.bar(

        df,

        x=x,

        y=y,

        orientation="h",

        color=x,

        color_continuous_scale="Purples"

    )

    return apply_layout(fig, title)


def scatter_chart(df, x, y, color, size, title):

    fig = px.scatter(

        df,

        x=x,

        y=y,

        color=color,

        size=size,

        color_continuous_scale="Purples"

    )

    return apply_layout(fig, title)


def pie_chart(df, names, values, title):

    fig = px.pie(

        df,

        names=names,

        values=values,

        hole=0.55,

        color_discrete_sequence=COLOR_SEQUENCE

    )

    return apply_layout(fig, title)


def donut_chart(df, names, values, title):

    fig = px.pie(

        df,

        names=names,

        values=values,

        hole=0.70,

        color_discrete_sequence=COLOR_SEQUENCE

    )

    return apply_layout(fig, title)


def histogram(df, x, title):

    fig = px.histogram(

        df,

        x=x,

        nbins=40,

        color_discrete_sequence=[COLOR_SEQUENCE[0]]

    )

    return apply_layout(fig, title)


def box_plot(df, x, y, title):

    fig = px.box(

        df,

        x=x,

        y=y,

        color=x,

        color_discrete_sequence=COLOR_SEQUENCE

    )

    return apply_layout(fig, title)


def gauge_chart(value, title):

    fig = go.Figure(

        go.Indicator(

            mode="gauge+number",

            value=value,

            title={"text": title},

            gauge={

                "axis": {"range": [0, 100]},

                "bar": {"color": "#7C3AED"},

                "steps": [

                    {"range": [0, 40], "color": "#EF4444"},

                    {"range": [40, 70], "color": "#F59E0B"},

                    {"range": [70, 100], "color": "#10B981"}

                ]

            }

        )

    )

    fig.update_layout(

        template="plotly_dark",

        paper_bgcolor="rgba(0,0,0,0)",

        plot_bgcolor="rgba(0,0,0,0)",

        height=350

    )

    return fig