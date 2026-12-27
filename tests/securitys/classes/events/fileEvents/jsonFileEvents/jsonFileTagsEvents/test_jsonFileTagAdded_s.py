"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileTagAdded
    target = JsonFileTarget()
