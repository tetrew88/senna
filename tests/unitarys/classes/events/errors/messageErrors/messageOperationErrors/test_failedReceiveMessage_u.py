"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedReceiveMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedReceiveMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedReceiveMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedReceiveMessage
    target = MessageTarget()
    mothers = (MessageOperationError,)
    defaultValues = {
        "messageAction": "receive",
        "eventType": "messageOperationError",
        "event": "failed receive message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed receive message error",
        "classDescription": "class contained all basic information/functinality of a failed receive message error"
    }
