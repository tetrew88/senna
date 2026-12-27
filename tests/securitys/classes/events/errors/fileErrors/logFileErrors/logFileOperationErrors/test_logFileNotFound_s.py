"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileOperationErrors.logFileNotFound import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileNotFound_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileNotFound

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileNotFound
    target = LogFileTarget()
