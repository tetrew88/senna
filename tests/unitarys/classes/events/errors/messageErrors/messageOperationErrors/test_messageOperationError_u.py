"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageOperationError
    target = MessageTarget()
    mothers = (MessageOperationEvent, MessageError)
    defaultValues = {
        "messageAction": "",
        "eventType": "messageOperationError",
        "event": "message operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message operation error",
        "classDescription": "class contained all basic information/functinality of all message operation error of the core"
    }
