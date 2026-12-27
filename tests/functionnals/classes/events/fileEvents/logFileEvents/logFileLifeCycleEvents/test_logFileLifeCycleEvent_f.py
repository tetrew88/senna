"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileLifeCycleEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileLifeCycleEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileLifeCycleEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileLifeCycleEvent
    target = LogFileTarget()
