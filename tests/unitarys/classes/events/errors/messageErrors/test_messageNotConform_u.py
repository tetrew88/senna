"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageNotConform
    target = MessageTarget()
    mothers = (ClassNotConform, MessageError)
    defaultValues = {
        "eventType": "messageError",
        "event": "message not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of message not conform error",
        "classDescription": "class contained all basic information/functinality of a message not conform error"
    }
