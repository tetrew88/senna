"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.jsonFileInactiveError import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileInactiveError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileInactiveError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileInactiveError
    target = JsonFileTarget()
