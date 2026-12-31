"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAccessErrors.failedCheckProtocolMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckProtocolMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckProtocolMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckProtocolMonitorChecksum
    target = ProtocolMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, ProtocolMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "protocolMonitorAccessError",
        "event": "failed check protocol monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check protocol monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check protocol monitor checksum error"
    }
