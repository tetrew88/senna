"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.failedAddMessageTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddMessageTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddMessageTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddMessageTag
    target = MessageTarget()
