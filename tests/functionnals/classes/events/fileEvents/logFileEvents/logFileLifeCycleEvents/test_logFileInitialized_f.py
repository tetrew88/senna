"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileInitialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileInitialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileInitialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileInitialized
    target = LogFileTarget()
