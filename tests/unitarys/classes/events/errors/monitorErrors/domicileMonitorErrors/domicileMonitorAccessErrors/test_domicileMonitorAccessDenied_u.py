"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorAccessErrors.domicileMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileMonitorAccessDenied
    target = DomicileMonitorTarget()
    mothers = (MonitorAccessDenied, DomicileMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "domicileMonitorAccessError",
        "event": "domicile monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of domicile monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a domicile monitor access denied error"
    }