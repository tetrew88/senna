"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.failedUpdateProtocolMonitorExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolMonitorExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolMonitorExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolMonitorExtraData
    target = ProtocolMonitorTarget()
    mothers = (FailedUpdateMonitorExtraData, ProtocolMonitorMetadataError)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "protocolMonitorMetadataError",
        "event": "failed update protocol monitor extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol monitor extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol monitor extra data error"
    }
