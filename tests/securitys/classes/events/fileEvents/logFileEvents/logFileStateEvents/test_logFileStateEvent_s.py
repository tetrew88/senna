"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileStateEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileStateEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileStateEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileStateEvent
    target = LogFileTarget()
