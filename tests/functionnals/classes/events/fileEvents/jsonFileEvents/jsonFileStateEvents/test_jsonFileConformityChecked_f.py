"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileConformityChecked
    target = JsonFileTarget()
