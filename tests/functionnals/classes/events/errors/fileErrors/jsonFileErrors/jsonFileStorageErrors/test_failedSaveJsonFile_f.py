"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedSaveJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveJsonFile
    target = JsonFileTarget()
