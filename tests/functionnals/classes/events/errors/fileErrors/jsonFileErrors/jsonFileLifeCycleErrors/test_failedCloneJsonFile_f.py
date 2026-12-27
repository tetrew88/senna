"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedCloneJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneJsonFile
    target = JsonFileTarget()
