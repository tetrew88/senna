"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageSerializationErrors.messageSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageSerializationError
    target = MessageTarget()
    mothers = (ClassSerializationError, MessageError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "messageSerializationError",
        "event": "message serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of message serialization error",
        "classDescription": "class contained all basic information/functinality of all message serialization error of the core"
    }
