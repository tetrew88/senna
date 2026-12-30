"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.failedUpdateProtocolDeviceDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolDeviceDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolDeviceDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolDeviceDescription
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "protocolDeviceMetadataError",
        "event": "failed update protocol device description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol device description error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol device description error"
    }