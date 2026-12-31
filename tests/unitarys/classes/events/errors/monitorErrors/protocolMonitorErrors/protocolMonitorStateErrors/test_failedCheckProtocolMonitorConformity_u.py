"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorStateErrors.failedCheckProtocolMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProtocolMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProtocolMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProtocolMonitorConformity
    target = ProtocolMonitorTarget()
    mothers = (FailedCheckMonitorConformity, ProtocolMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolMonitorStateError",
        "event": "failed check protocol monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check protocol monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check protocol monitor conformity error"
    }
