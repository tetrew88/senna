"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.domicileMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorAccessError
    target = DomicileMonitorTarget()
    mothers = (MonitorAccessError, DomicileMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "domicileMonitorAccessError",
        "event": "domicile monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of domicile monitor access error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor access error"
    }