"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.jsonFileInformationErrors.jsonFileInformationError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileInformationError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileInformationError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileInformationError
    target = JsonFileTarget()
