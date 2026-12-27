"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileInitialized import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileInitialized_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileInitialized

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileInitialized
    target = LogFileTarget()
