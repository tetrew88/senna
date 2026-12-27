"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileLifeCycleEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileLifeCycleEvent
    target = LogFileTarget()
