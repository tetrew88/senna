"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedActivateFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateFile
    target = FileTarget()
