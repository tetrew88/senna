"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonFileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonFileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonFileExtraData
    target = JsonFileTarget()
