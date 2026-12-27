"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedUpdateJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonFile
    target = JsonFileTarget()
