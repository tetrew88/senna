"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedAddSystemComponentTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddSystemComponentTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddSystemComponentTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddSystemComponentTag
    target = SystemComponentTarget()
