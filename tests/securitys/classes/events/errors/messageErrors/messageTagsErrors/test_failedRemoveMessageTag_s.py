"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.failedRemoveMessageTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveMessageTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveMessageTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveMessageTag
    target = MessageTarget()
