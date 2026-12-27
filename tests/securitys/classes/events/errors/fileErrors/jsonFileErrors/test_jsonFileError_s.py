"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileError
    target = JsonFileTarget()
