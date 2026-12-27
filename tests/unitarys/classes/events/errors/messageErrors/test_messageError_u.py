"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageError
    target = MessageTarget()
    mothers = (MessageEvent, ClassError)
    defaultValues = {
        "eventType": "messageError",
        "event": "message error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of message error",
        "classDescription": "class contained all basic information/functinality of all message error of the core"
    }
