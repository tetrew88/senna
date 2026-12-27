"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.failedUpdateFileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateFileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateFileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateFileTags
    target = FileTarget()
