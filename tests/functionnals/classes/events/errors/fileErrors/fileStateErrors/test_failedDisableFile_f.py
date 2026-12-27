"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStateErrors.failedDisableFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableFile
    target = FileTarget()
