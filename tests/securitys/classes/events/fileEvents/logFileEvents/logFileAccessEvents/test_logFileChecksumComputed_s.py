"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileChecksumComputed
    target = LogFileTarget()
