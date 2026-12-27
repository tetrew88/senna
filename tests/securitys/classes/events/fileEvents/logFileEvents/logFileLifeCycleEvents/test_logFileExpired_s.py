"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileExpired
    target = LogFileTarget()
