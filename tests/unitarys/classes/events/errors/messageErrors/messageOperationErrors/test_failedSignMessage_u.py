"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.failedSignMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSignMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSignMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSignMessage
    target = MessageTarget()
    mothers = (MessageOperationError,)
    defaultValues = {
        "messageAction": "sign",
        "eventType": "messageOperationError",
        "event": "failed sign message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed sign message error",
        "classDescription": "class contained all basic information/functinality of a failed sign message error"
    }
