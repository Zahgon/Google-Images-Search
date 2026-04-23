import os
import curses
import requests
import threading
from PIL import Image, UnidentifiedImageError
from resizeimage import resizeimage, imageexceptions

from .meta import __version__
from .google_api import GoogleCustomSearch


IMAGES_NUM_LIMIT = 10

class FetchResizeSave(object):
    """Class with resizing and downloading logic"""

    def __init__(self, developer_key, custom_search_cx,
                 progressbar_fn=None, validate_images=True):

        # initialise google api
        self._google_custom_search = GoogleCustomSearch(
            developer_key, custom_search_cx, self)

        self._search_result = []
        self.validate_images = validate_images

        self._stdscr = None
        self._progress = False
        self._chunk_sizes = {}
        self.zero_return = False
        self._terminal_lines = {}
        self._download_progress = {}
        self._search_for_more = False
        self._report_progress = progressbar_fn

        self._set_data()

        self._page = 1
        self._number_of_images = None

        if progressbar_fn:
            # user inserted progressbar fn
            self._progress = True

    def __enter__(self):
        """Entering a terminal window setup
        :return: self
        """

        self._report_progress = self.__report_progress
        self._progress = True

        # set terminal screen
        self._stdscr = curses.initscr()
        self._stdscr.keypad(True)
        curses.cbreak()
        curses.noecho()

        # show terminal header information
        self._stdscr.addstr(0, 0, f'GOOGLE IMAGES SEARCH {__version__}')

        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Exiting terminal window and putting all back as it was
        :param exc_type:
        :param exc_val:
        :param exc_tb:
        :return:
        """

        self._progress = False

        # reverse all as it was
        self._stdscr.keypad(False)
        curses.nocbreak()
        curses.echo()
        curses.endwin()

    def _set_data(self, search_params=None, path_to_dir=False,
                  width=None, height=None, custom_image_name=None, cache_discovery=True):
        """Set data for Google api search, save and resize
        :param search_params: parameters for Google API Search
        :param path_to_dir: path where the images should be downloaded
        :param width: crop width of the images
        :param height: crop height of the images
        :param custom_image_name: define custom filename
        :param cache_discovery: whether or not to cache the discovery doc
        :return: None
        """
        pass

    def _get_data(self):
        """Get data for Google api search, save and resize
        :return: tuple
        """
        pass

    def search(self, search_params, path_to_dir=False, width=None,
               height=None, custom_image_name=None, cache_discovery=False):
        """Fetched images using Google API and does the download and resize
        if path_to_dir and width and height variables are provided.
        :param search_params: parameters for Google API Search
        :param path_to_dir: path where the images should be downloaded
        :param width: crop width of the images
        :param height: crop height of the images
        :param custom_image_name: define custom filename
        :param cache_discovery: whether or not to cache the discovery doc
        :return: None
        """
        pass

    def _search_images(self, search_params, path_to_dir=False, width=None,
                       height=None, _custom_image_name=None, cache_discovery=False):
        """Fetched images using Google API and does the download and resize
        if path_to_dir and width and height variables are provided.
        :param search_params: parameters for Google API Search
        :param path_to_dir: path where the images should be downloaded
        :param width: crop width of the images
        :param height: crop height of the images
        :param _custom_image_name: define custom filename
        :param cache_discovery: whether or not to cache the discovery doc
        :return: None
        """
        pass

    def _next_page(self):
        """Run search again if validation removed some images
        and desired number of images haven't been reached
        :return: None
        """
        pass

    def next_page(self):
        """Get next batch of images.
        Number of images is defined with num search parameter.
        :return: None
        """
        pass

    def set_chunk_size(self, url, content_size):
        """Set images chunk size according to its size
        :param url: image url
        :param content_size: image size
        :return: None
        """
        pass

    def _download_and_resize(self, path_to_dir, image, width, height):
        """Method used for threading
        :param path_to_dir: path to download dir
        :param image: image object
        :param width: crop width
        :param height: crop height
        :return: None
        """
        pass

    def results(self):
        """Returns objects of downloaded images
        :return: list
        """
        pass

    def download(self, url, path_to_dir):
        """Downloads image from url to path dir
        Used only by GSImage class
        :param url: image url
        :param path_to_dir: path to directory where image should be saved
        :return: path to image
        """
        pass

    def get_raw_data(self, url):
        """Generator method for downloading images in chunks
        :param url: url to image
        :return: raw image data
        """
        pass

    @staticmethod
    def resize(path_to_image, width, height):
        """Resize the image and save it again.
        :param path_to_image: os.path
        :param width: int
        :param height: int
        :return: None
        """
        pass

    def __report_progress(self, url, progress):
        """Prints a progress bar in terminal
        :param url:
        :param progress:
        :return:
        """
        pass


class GSImage(object):
    """Class for handling one image"""

    def __init__(self, fetch_resize_save):
        self._fetch_resize_save = fetch_resize_save

        self._url = None
        self._path = None
        self._referrer_url = None

        self.resized = False

    @property
    def url(self):
        """Returns the image url
        :return: url
        """
        pass

    @url.setter
    def url(self, image_url):
        """Sets the image url
        :param image_url: url
        :return: None
        """
        pass

    @property
    def path(self):
        """Returns image path
        :return: path
        """
        pass

    @path.setter
    def path(self, image_path):
        """Sets image path
        :param image_path: path
        :return: None
        """
        pass

    @property
    def referrer_url(self):
        """Returns image referrer url
        :return: referrer_url
        """
        pass

    @referrer_url.setter
    def referrer_url(self, referrer_url):
        """Sets image referrer url
        :param referrer_url: referrer url
        :return: None
        """
        pass

    def download(self, path_to_dir):
        """Downloads image from url to path
        :param path_to_dir: path
        :return: None
        """
        pass

    def get_raw_data(self):
        """Gets images raw data
        :return: raw data
        """
        pass

    def copy_to(self, obj, raw_data=None):
        """Copies raw image data to another object, preferably BytesIO
        :param obj: BytesIO
        :param raw_data: raw data
        :return: None
        """
        pass

    def resize(self, width, height):
        """Resize the image
        :param width: int
        :param height: int
        :return: None
        """
        pass
