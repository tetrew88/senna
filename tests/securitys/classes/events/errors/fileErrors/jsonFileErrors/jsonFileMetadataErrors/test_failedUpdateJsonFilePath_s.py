"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFilePath import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonFilePath_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonFilePath

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonFilePath
    target = JsonFileTarget()
