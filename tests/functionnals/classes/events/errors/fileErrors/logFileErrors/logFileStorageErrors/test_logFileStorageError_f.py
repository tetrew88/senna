"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.logFileErrors.logFileStorageErrors.logFileStorageError import *
from tests.commons.commonTargetEventTests_f import *

class Test_logFileStorageError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the LogFileStorageError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = LogFileStorageError
    target = LogFileTarget()
