"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.unknownError import *
from tests.commons.commonEventTests_f import *

class Test_unknownError_f(CommonEventTests_f, unittest.TestCase):
    """
        functional testing class of the UnknownError

            heritage:
                CommonEventTests_f
    """

    eventClass = UnknownError
