"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentTagsErrors.failedRemoveSystemComponentTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveSystemComponentTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveSystemComponentTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveSystemComponentTag
    target = SystemComponentTarget()
