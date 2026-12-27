"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileTagsEvents.logFileTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileTagAdded
    target = LogFileTarget()
