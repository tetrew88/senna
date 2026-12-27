"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedRegisterFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterFile
    target = FileTarget()
