"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.monitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorAccessDenied
    target = MonitorTarget()
    mothers = (MonitorAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "monitorAccessError",
        "event": "monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a monitor access denied error"
    }
