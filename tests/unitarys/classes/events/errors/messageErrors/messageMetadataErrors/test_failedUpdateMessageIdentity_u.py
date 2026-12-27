"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.messageErrors.messageMetadataErrors.failedUpdateMessageIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateMessageIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateMessageIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateMessageIdentity
    target = MessageTarget()
    mothers = (MessageMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "messageMetadataError",
        "event": "failed update message identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update message identity error",
        "classDescription": "class contained all basic information/functinality of a failed update message identity error"
    }
