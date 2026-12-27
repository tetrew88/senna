"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileStateChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileStateChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileStateChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileStateChanged
    target = LogFileTarget()
