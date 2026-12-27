"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedReadMessageContent import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedReadMessageContent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedReadMessageContent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedReadMessageContent
    target = MessageTarget()
