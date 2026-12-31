"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorNotConform
    target = ProtocolMonitorTarget()
    mothers = (MonitorNotConform, ProtocolMonitorError)
    defaultValues = {
        "eventType": "protocolMonitorError",
        "event": "protocol monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of protocol monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor not conform error"
    }
