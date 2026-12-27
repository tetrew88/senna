"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFileExtraData
    target = FileTarget()
