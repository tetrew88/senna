"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolDescription
    target = ProtocolTarget()
    mothers = (ProtocolMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "protocolMetadataError",
        "event": "failed update protocol description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol description error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol description error"
    }