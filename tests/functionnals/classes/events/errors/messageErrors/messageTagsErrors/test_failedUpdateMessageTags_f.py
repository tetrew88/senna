"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.failedUpdateMessageTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateMessageTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateMessageTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateMessageTags
    target = MessageTarget()
