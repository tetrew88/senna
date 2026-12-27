"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileValidityChecked import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileValidityChecked_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileValidityChecked

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileValidityChecked
    target = LogFileTarget()
