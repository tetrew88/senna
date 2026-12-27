"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileUnlockedError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileUnlockedError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileUnlockedError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileUnlockedError
    target = JsonFileTarget()
