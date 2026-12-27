"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileAccessEvents.jsonLogFileChecksumComputed import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonLogFileChecksumComputed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonLogFileChecksumComputed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonLogFileChecksumComputed
    target = JsonLogFileTarget()
