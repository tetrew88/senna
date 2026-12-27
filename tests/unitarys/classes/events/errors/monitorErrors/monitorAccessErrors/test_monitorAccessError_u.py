"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorAccessErrors.monitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorAccessError
    target = MonitorTarget()
    mothers = (ClassAccessError, MonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "monitorAccessError",
        "event": "monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of monitor access error",
        "classDescription": "class contained all basic information/functinality of all monitor access error of the core"
    }
