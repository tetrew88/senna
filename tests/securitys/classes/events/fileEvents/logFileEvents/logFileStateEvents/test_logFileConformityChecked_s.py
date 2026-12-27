"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileConformityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileConformityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileConformityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileConformityChecked
    target = LogFileTarget()
