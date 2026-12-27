"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedUnregisterJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnregisterJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnregisterJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnregisterJsonFile
    target = JsonFileTarget()
