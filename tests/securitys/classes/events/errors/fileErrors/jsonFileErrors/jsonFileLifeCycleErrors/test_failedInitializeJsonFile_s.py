"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedInitializeJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeJsonFile
    target = JsonFileTarget()
