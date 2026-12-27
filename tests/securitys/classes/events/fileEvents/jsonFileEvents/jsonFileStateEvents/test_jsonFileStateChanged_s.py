"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileStateChanged
    target = JsonFileTarget()
