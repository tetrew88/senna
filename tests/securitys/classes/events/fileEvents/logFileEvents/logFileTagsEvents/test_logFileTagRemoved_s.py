"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileTagRemoved
    target = LogFileTarget()
