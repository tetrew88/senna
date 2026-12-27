"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedCreateJsonFile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateJsonFile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateJsonFile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateJsonFile
    target = JsonFileTarget()
