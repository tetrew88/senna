"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedCloneJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneJsonFile
    target = JsonFileTarget()
