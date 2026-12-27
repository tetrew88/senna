"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileError
    target = LogFileTarget()
