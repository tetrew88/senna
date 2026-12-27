"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.invalidJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidJsonFile
    target = JsonFileTarget()
