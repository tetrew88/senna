"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileChecksumVerified
    target = LogFileTarget()
