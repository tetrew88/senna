"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileLifeCycleEvents.jsonFileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileCloned
    target = JsonFileTarget()
