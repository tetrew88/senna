"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileValidityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileValidityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileValidityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileValidityChecked
    target = JsonFileTarget()
