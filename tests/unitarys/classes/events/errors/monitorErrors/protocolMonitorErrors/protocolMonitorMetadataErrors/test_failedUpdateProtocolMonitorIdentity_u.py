"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.failedUpdateProtocolMonitorIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolMonitorIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolMonitorIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolMonitorIdentity
    target = ProtocolMonitorTarget()
    mothers = (FailedUpdateMonitorIdentity, ProtocolMonitorMetadataError)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "protocolMonitorMetadataError",
        "event": "failed update protocol monitor identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol monitor identity error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol monitor identity error"
    }
