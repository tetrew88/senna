"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileConformityChecked
    target = LogFileTarget()
