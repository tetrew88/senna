"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageOperationErrors.invalidMessageSignature import *
from tests.commons.commonTargetEventTests_u import *

class Test_invalidMessageSignature_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the InvalidMessageSignature

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = InvalidMessageSignature
    target = MessageTarget()
    mothers = (MessageOperationError,)
    defaultValues = {
        "messageAction": "verify",
        "eventType": "messageOperationError",
        "event": "invalid message signature",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of invalid message signature error",
        "classDescription": "class contained all basic information/functinality of an invalid message signature error"
    }
