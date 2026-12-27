"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileChecksumVerified
    target = JsonLogFileTarget()
