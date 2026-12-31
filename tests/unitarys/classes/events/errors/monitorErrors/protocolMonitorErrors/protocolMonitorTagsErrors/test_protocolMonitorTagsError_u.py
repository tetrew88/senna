"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorTagsErrors.protocolMonitorTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorTagsError
    target = ProtocolMonitorTarget()
    mothers = (MonitorTagsError, ProtocolMonitorError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "protocolMonitorTagsError",
        "event": "protocol monitor tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol monitor tags error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor tags error"
    }
