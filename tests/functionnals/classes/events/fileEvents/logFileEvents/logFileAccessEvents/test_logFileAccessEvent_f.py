"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileAccessEvent
    target = LogFileTarget()
