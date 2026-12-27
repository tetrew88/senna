"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileMetadataErrors.failedUpdateFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateFilePath
    target = FileTarget()
