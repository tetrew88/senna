"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStorageEvents.logFileStorageEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileStorageEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileStorageEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileStorageEvent
    target = LogFileTarget()
