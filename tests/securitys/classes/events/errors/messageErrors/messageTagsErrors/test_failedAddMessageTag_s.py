"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.failedAddMessageTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddMessageTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddMessageTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddMessageTag
    target = MessageTarget()
