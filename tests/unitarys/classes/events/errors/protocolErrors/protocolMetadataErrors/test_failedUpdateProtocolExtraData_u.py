"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolMetadataErrors.failedUpdateProtocolExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolExtraData
    target = ProtocolTarget()
    mothers = (ProtocolMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "protocolMetadataError",
        "event": "failed update protocol extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol extra data error"
    }