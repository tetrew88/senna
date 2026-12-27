"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.messageRefused import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageRefused_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageRefused

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageRefused
    target = MessageTarget()
    mothers = (MessageOperationError,)
    defaultValues = {
        "messageAction": "receive",
        "eventType": "messageOperationError",
        "event": "message refused",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of message refused error",
        "classDescription": "class contained all basic information/functinality of a message refused error"
    }
