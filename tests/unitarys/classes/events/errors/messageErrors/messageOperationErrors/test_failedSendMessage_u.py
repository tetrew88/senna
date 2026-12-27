"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedSendMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSendMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSendMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSendMessage
    target = MessageTarget()
    mothers = (MessageOperationError,)
    defaultValues = {
        "messageAction": "send",
        "eventType": "messageOperationError",
        "event": "failed send message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed send message error",
        "classDescription": "class contained all basic information/functinality of a failed send message error"
    }
