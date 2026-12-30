"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.domicileMonitorEvents.domicileMonitorAccessEvents.domicileMonitorChecksumVerified import *
from tests.commons.commonOperationTests_u import *

class Test_domicileMonitorChecksumVerified_u(CommonChecksumVerifiedTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorChecksumVerified

            heritage:
                CommonChecksumVerifiedTests_u
    """

    eventClass = DomicileMonitorChecksumVerified
    target = DomicileMonitorTarget()
    mothers = (MonitorChecksumVerified, DomicileMonitorAccessEvent)
    defaultValues = {
        "isValid": True,
        "accessorName": "",
        "accessType": "verify",
        "eventType": "domicileMonitorAccessEvent",
        "event": "domicile monitor checksum verified",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile monitor checksum verified event",
        "classDescription": "class contained all basic information/functinality of a domicile monitor checksum verified event"
    }