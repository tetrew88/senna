"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileAccessEvents.jsonFileInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileInspected
    target = JsonFileTarget()
