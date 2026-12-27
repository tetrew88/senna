"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonFileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonFileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonFileExtraData
    target = JsonFileTarget()
