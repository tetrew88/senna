"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileOperationErrors.jsonFileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileNotFound
    target = JsonFileTarget()
