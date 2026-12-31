"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMonitorAttributeNotConform
    target = ProtocolMonitorTarget()
    mothers = (MonitorAttributeNotConform, ProtocolMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "protocolMonitorError",
        "event": "protocol monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of protocol monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a protocol monitor attribute not conform error"
    }
