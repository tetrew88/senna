"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileAccessError
    target = JsonFileTarget()
