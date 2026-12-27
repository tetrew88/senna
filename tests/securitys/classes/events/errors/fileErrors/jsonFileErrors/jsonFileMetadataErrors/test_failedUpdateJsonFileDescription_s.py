"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonFileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonFileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonFileDescription
    target = JsonFileTarget()
