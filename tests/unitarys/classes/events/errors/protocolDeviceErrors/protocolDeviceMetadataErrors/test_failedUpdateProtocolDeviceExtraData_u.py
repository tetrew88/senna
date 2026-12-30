"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.failedUpdateProtocolDeviceExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolDeviceExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolDeviceExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolDeviceExtraData
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "protocolDeviceMetadataError",
        "event": "failed update protocol device extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol device extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol device extra data error"
    }