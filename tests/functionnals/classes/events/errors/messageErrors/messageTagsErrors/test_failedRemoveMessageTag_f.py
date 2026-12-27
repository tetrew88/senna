"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.failedRemoveMessageTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveMessageTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveMessageTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveMessageTag
    target = MessageTarget()
