"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileStateEvents.jsonLogFileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileConformityChecked
    target = JsonLogFileTarget()
