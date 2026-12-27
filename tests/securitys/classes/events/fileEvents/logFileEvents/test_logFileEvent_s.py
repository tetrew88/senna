"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileEvent
    target = LogFileTarget()
