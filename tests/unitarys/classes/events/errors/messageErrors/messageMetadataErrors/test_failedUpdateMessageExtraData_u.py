"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMessageExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMessageExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMessageExtraData
    target = MessageTarget()
    mothers = (MessageMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "messageMetadataError",
        "event": "failed update message extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update message extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update message extra data error"
    }
