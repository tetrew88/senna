"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageSerializationErrors.failedDeserializeMessage import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeMessage_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeMessage

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeMessage
    target = MessageTarget()
    mothers = (MessageSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "messageSerializationError",
        "event": "failed deserialize message",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize message error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize message error"
    }
