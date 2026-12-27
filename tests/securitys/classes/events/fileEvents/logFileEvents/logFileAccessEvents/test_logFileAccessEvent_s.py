"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileAccessEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileAccessEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileAccessEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileAccessEvent
    target = LogFileTarget()
