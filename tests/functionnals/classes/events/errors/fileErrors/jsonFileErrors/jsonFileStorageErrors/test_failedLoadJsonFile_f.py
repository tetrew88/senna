"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStorageErrors.failedLoadJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadJsonFile
    target = JsonFileTarget()
