"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileLifeCycleEvents.logFileCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileCloned
    target = LogFileTarget()
