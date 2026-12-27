"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileStateErrors.failedDisableJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableJsonFile
    target = JsonFileTarget()
