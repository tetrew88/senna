"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFileExtraData
    target = FileTarget()
