"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.failedCheckDomicileMonitorChecksum import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckDomicileMonitorChecksum_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckDomicileMonitorChecksum

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckDomicileMonitorChecksum
    target = DomicileMonitorTarget()
    mothers = (FailedCheckMonitorChecksum, DomicileMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "verify",
        "eventType": "domicileMonitorAccessError",
        "event": "failed check domicile monitor checksum",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check domicile monitor checksum error",
        "classDescription": "class contained all basic information/functinality of a failed check domicile monitor checksum error"
    }