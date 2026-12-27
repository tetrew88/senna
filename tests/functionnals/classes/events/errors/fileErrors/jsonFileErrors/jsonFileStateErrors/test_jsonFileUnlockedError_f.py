"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileUnlockedError import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileUnlockedError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileUnlockedError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileUnlockedError
    target = JsonFileTarget()
