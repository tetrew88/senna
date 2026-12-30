"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolDeviceErrors.protocolDeviceMetadataErrors.failedUpdateProtocolDeviceSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolDeviceSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolDeviceSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolDeviceSourceName
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "protocolDeviceMetadataError",
        "event": "failed update protocol device source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol device source name error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol device source name error"
    }