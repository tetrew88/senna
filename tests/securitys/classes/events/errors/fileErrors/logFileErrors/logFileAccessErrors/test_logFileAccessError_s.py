"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileAccessErrors.logFileAccessError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileAccessError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileAccessError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileAccessError
    target = LogFileTarget()
