"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.failedUpdateProtocolDeviceIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolDeviceIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolDeviceIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolDeviceIdentity
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "protocolDeviceMetadataError",
        "event": "failed update protocol device identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol device identity error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol device identity error"
    }