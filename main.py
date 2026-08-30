from dotenv import load_dotenv

from tmdb.pipeline import Pipeline

# 1. Load API key from .env file into environment variables
load_dotenv()


def main():
    print("Running TMDB Data Pipeline...")

    # 2. Execute pipeline logic
    pipeline = Pipeline("pipeline.cfg")
    pipeline.run()

    print("Pipeline completed successfully!")


# 3. Entry point trigger
if __name__ == "__main__":
    main()
