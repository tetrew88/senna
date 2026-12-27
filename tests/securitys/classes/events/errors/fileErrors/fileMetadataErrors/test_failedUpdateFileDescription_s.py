"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFileDescription
    target = FileTarget()
