"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorOperationErrors.failedCheckProtocols import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProtocols_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProtocols

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProtocols
    target = ProtocolMonitorTarget()
    mothers = (FailedExecuteMonitorCheck, ProtocolMonitorOperationError)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "protocolMonitorOperationError",
        "event": "failed check protocols",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check protocols error",
        "classDescription": "class contained all basic information/functinality of a failed check protocols error"
    }
