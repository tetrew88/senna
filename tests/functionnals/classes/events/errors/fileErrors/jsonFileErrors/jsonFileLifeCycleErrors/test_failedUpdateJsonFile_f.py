"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedUpdateJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonFile
    target = JsonFileTarget()
