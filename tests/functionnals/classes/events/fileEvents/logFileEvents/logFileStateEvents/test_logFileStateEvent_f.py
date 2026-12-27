"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileStateEvent
    target = LogFileTarget()
