"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.logFileStorageError import *
from tests.commons.commonTargetEventTests_s import *

class Test_logFileStorageError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the LogFileStorageError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = LogFileStorageError
    target = LogFileTarget()
