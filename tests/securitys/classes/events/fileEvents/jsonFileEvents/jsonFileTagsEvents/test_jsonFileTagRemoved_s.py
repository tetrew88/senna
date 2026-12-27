"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileTagRemoved
    target = JsonFileTarget()
