"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFileSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFileSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFileSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFileSourceName
    target = FileTarget()
