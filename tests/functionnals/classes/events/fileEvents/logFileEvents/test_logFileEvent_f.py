"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileEvent
    target = LogFileTarget()
