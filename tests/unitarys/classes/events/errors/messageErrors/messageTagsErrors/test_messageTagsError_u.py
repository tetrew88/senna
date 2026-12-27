"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageTagsErrors.messageTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageTagsError
    target = MessageTarget()
    mothers = (ClassTagsError, MessageError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "messageTagsError",
        "event": "message tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of message tags error",
        "classDescription": "class contained all basic information/functinality of all message tags error of the core"
    }
