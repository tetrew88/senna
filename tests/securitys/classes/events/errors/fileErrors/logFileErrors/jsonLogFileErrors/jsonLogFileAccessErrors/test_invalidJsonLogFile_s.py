"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.jsonLogFileErrors.jsonLogFileAccessErrors.invalidJsonLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidJsonLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidJsonLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidJsonLogFile
    target = JsonLogFileTarget()
