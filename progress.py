
import matplotlib.pyplot as plt


def show_progress(my_curser):

    # Fetch previous typing records
    sql = """
    SELECT Date, Time, Speed, `Accuracy in %`
    FROM user_data
    ORDER BY `S.No` ASC
    """

    my_curser.execute(sql)
    records = my_curser.fetchall()

    if not records:
        print("\nNo previous records found!")
        return

    dates = []
    speeds = []
    accuracy = []

    for row in records:
        dates.append(str(row[0]) + "\n" + str(row[1])[:8])
        speeds.append(float(row[2]))
        accuracy.append(float(row[3]))

    # Create two graphs
    fig, ax = plt.subplots(2, 1, figsize=(11, 8))

    # Graph 1: Typing Speed
    ax[0].plot(
        dates, speeds,
        marker='o',
        linewidth=2,
        label="Typing Speed"
    )

    ax[0].set_title("Typing Speed Progress")
    ax[0].set_xlabel("Test Date and Time")
    ax[0].set_ylabel("Words Per Minute (WPM)")
    ax[0].grid(True)
    ax[0].legend()

    # Graph 2: Accuracy
    ax[1].plot(
        dates, accuracy,
        marker='o',
        linewidth=2,
        label="Accuracy"
    )

    ax[1].set_title("Typing Accuracy Progress")
    ax[1].set_xlabel("Test Date and Time")
    ax[1].set_ylabel("Accuracy (%)")
    ax[1].set_ylim(0, 105)
    ax[1].grid(True)
    ax[1].legend()

    plt.tight_layout()
    plt.show()
