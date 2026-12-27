"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageSerializationErrors.failedSerializeMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeMessage
    target = MessageTarget()
    mothers = (MessageSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "messageSerializationError",
        "event": "failed serialize message",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize message error",
        "classDescription": "class contained all basic information/functinality of a failed serialize message error"
    }
