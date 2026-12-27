"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMessageSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMessageSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMessageSourceName
    target = MessageTarget()
    mothers = (MessageMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "messageMetadataError",
        "event": "failed update message source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update message source name error",
        "classDescription": "class contained all basic information/functinality of a failed update message source name error"
    }
