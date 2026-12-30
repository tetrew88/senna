"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.protocolDeviceMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceMetadataError
    target = ProtocolDeviceTarget()
    mothers = (ClassMetadataError, ProtocolDeviceError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "protocolDeviceMetadataError",
        "event": "protocol device metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol device metadata error",
        "classDescription": "class contained all basic information/functinality of all protocol device metadata error of the core"
    }