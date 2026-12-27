"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileConformityChecked
    target = JsonFileTarget()
