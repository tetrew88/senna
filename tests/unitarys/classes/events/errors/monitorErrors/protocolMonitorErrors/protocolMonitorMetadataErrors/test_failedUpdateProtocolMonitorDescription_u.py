"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.failedUpdateProtocolMonitorDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolMonitorDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolMonitorDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolMonitorDescription
    target = ProtocolMonitorTarget()
    mothers = (FailedUpdateMonitorDescription, ProtocolMonitorMetadataError)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "protocolMonitorMetadataError",
        "event": "failed update protocol monitor description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol monitor description error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol monitor description error"
    }
