"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAccessErrors.messageAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageAccessError
    target = MessageTarget()
    mothers = (ClassAccessError, MessageError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "messageAccessError",
        "event": "message access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of message access error",
        "classDescription": "class contained all basic information/functinality of all message access error of the core"
    }
