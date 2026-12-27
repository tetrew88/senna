"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageAttributeNotConform
    target = MessageTarget()
    mothers = (ClassAttributeNotConform, MessageError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "messageError",
        "event": "message attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of message attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a message attribute not conform error"
    }
