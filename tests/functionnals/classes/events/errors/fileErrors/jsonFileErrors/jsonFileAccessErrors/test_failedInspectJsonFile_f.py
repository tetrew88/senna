"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileAccessErrors.failedInspectJsonFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectJsonFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectJsonFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectJsonFile
    target = JsonFileTarget()
