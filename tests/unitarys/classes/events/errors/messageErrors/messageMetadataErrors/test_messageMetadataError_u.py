"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.messageMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_messageMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MessageMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MessageMetadataError
    target = MessageTarget()
    mothers = (ClassMetadataError, MessageError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "messageMetadataError",
        "event": "message metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of message metadata error",
        "classDescription": "class contained all basic information/functinality of all message metadata error of the core"
    }
