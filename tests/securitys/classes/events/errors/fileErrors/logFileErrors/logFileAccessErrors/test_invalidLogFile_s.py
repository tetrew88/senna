"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.invalidLogFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_invalidLogFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the InvalidLogFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = InvalidLogFile
    target = LogFileTarget()
