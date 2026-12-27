"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.invalidJsonLogFileChecksum import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidJsonLogFileChecksum_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidJsonLogFileChecksum

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidJsonLogFileChecksum
    target = JsonLogFileTarget()
