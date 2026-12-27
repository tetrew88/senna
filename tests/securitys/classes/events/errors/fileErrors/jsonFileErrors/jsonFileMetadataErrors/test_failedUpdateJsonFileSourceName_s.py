"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonFileSourceName
    target = JsonFileTarget()
