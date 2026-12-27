"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedReadMessageContent import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedReadMessageContent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedReadMessageContent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedReadMessageContent
    target = MessageTarget()
