"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolIdentity
    target = ProtocolTarget()
    mothers = (ProtocolMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "protocolMetadataError",
        "event": "failed update protocol identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol identity error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol identity error"
    }