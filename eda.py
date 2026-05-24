import matplotlib.pyplot as plt
import seaborn as sns


def show_histogram(df):

    plt.hist(df['rating'])

    plt.title("Histogram")

    plt.show()


def show_line(df):

    plt.plot(df['actual_price'])

    plt.title("Line Chart")

    plt.show()


def show_heatmap(df):

    heatmap_df = df[
        [
            'actual_price',
            'discounted_price',
            'rating'
        ]
    ]

    sns.heatmap(
        heatmap_df.corr(),
        annot=True
    )

    plt.title("Heatmap")

    plt.show()

def show_scatter(df):

    plt.scatter(
        df['actual_price'],
        df['rating']
    )

    plt.xlabel("Actual Price")

    plt.ylabel("Rating")

    plt.title("Scatter Plot")

    plt.show()
def show_bar(df):

    top_products = (
        df['product_name']
        .value_counts()
        .head(5)
    )

    plt.bar(
        top_products.index,
        top_products.values
    )

    plt.xticks(rotation=90)

    plt.title("Top Products")

    plt.show()
def show_pie(df):

    rating_counts = (
        df['rating']
        .round()
        .value_counts()
    )

    plt.pie(
        rating_counts.values,
        labels=rating_counts.index,
        autopct='%1.1f%%'
    )

    plt.title("Ratings Distribution")

    plt.show()

def show_box(df):

    sns.boxplot(
        x=df['actual_price']
    )

    plt.title("Box Plot")

    plt.show()




