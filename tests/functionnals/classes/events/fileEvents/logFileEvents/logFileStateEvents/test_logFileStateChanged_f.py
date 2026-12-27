"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileStateEvents.logFileStateChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileStateChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileStateChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileStateChanged
    target = LogFileTarget()
