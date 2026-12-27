"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.failedAddFileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddFileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddFileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddFileTag
    target = FileTarget()
