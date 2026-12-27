"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.messageAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageAccessDenied
    target = MessageTarget()
    mothers = (MessageAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "messageAccessError",
        "event": "message access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of message access denied error",
        "classDescription": "class contained all basic information/functinality of a message access denied error"
    }
