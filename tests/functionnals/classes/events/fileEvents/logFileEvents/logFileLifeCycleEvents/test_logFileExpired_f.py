"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileExpired
    target = LogFileTarget()
