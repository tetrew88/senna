"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileChecksumVerified import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileChecksumVerified_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileChecksumVerified

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileChecksumVerified
    target = JsonLogFileTarget()
