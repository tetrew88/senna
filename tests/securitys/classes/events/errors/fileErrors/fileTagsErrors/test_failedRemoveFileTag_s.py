"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.failedRemoveFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveFileTag
    target = FileTarget()
