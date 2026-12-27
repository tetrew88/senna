"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileStorageErrors.failedLoadFile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadFile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadFile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadFile
    target = FileTarget()
