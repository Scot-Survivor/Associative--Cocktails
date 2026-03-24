import pickle
import typing
import logging

from cocktail_types import Cocktail


logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def main():
    handle = open("cocktails.pickle", "rb")
    cocktails: List[Cocktail] = pickle.load(handle)
    handle.close()
    logging.info(f"Loaded: {len(cocktails):,} cocktails")
    # convert to needed array
    data =


if __name__ == "__main__":
    main()
    quit(1)