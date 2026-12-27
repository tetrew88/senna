"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedRegisterJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterJsonFile
    target = JsonFileTarget()
