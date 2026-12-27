"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.invalidJsonLogFileChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_invalidJsonLogFileChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the InvalidJsonLogFileChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = InvalidJsonLogFileChecksum
    target = JsonLogFileTarget()
