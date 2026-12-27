"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileAccessEvents.logFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileChecksumVerified
    target = LogFileTarget()
