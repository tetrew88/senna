"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.failedUpdateMessageTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateMessageTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateMessageTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateMessageTags
    target = MessageTarget()
