"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMessageDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMessageDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMessageDescription
    target = MessageTarget()
    mothers = (MessageMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "messageMetadataError",
        "event": "failed update message description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update message description error",
        "classDescription": "class contained all basic information/functinality of a failed update message description error"
    }
