"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageAlreadyReceived import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageAlreadyReceived_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageAlreadyReceived

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageAlreadyReceived
    target = MessageTarget()
    mothers = (MessageOperationError,)
    defaultValues = {
        "messageAction": "receive",
        "eventType": "messageOperationError",
        "event": "message already received",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of message already received error",
        "classDescription": "class contained all basic information/functinality of a message already received error"
    }
