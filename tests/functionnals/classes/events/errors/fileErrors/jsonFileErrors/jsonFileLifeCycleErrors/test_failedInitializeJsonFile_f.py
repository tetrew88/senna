"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileLifeCycleErrors.failedInitializeJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeJsonFile
    target = JsonFileTarget()
