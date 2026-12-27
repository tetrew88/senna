"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedActivateJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateJsonFile
    target = JsonFileTarget()
