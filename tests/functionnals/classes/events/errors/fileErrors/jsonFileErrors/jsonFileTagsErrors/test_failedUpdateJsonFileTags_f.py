"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileTagsErrors.failedUpdateJsonFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateJsonFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateJsonFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateJsonFileTags
    target = JsonFileTarget()
