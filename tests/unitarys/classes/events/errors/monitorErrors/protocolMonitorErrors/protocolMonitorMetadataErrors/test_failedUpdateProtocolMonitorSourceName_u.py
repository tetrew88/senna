"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorMetadataErrors.failedUpdateProtocolMonitorSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolMonitorSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolMonitorSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolMonitorSourceName
    target = ProtocolMonitorTarget()
    mothers = (FailedUpdateMonitorSourceName, ProtocolMonitorMetadataError)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "protocolMonitorMetadataError",
        "event": "failed update protocol monitor source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol monitor source name error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol monitor source name error"
    }
