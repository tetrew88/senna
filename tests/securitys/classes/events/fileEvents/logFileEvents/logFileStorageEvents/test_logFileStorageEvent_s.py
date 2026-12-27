"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileStorageEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileStorageEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileStorageEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileStorageEvent
    target = LogFileTarget()
