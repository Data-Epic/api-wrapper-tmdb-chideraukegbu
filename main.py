from tmdb.pipeline import Pipeline


def main():
    pipeline_instance = Pipeline("pipeline.cfg")
    pipeline_instance.run()


if __name__ == "__main__":
    main()
