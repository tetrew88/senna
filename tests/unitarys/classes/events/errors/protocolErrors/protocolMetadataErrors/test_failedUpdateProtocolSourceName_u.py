"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolSourceName
    target = ProtocolTarget()
    mothers = (ProtocolMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "protocolMetadataError",
        "event": "failed update protocol source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol source name error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol source name error"
    }