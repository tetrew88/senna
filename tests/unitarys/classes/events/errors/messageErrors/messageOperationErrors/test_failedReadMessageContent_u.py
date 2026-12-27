"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedReadMessageContent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReadMessageContent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReadMessageContent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReadMessageContent
    target = MessageTarget()
    mothers = (MessageOperationError,)
    defaultValues = {
        "messageAction": "read",
        "eventType": "messageOperationError",
        "event": "failed read message content",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed read message content error",
        "classDescription": "class contained all basic information/functinality of a failed read message content error"
    }
