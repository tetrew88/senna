"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageTooOld import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageTooOld_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageTooOld

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageTooOld
    target = MessageTarget()
    mothers = (MessageOperationError,)
    defaultValues = {
        "messageAction": "verify",
        "eventType": "messageOperationError",
        "event": "message too old",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of message too old error",
        "classDescription": "class contained all basic information/functinality of a message too old error"
    }
