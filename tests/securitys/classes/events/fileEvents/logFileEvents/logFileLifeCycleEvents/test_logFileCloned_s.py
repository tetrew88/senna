"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileCloned
    target = LogFileTarget()
