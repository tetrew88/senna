"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.failedUpdateJsonFileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonFileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonFileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonFileTags
    target = JsonFileTarget()
