"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.unknownError import *
from tests.commons.commonEventTests_s import *

class Test_unknownError_s(CommonEventTests_s, unittest.TestCase):
    """
        security testing class of the UnknownError

            heritage:
                CommonEventTests_s
    """

    eventClass = UnknownError
