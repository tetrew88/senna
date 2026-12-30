"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.programmedTaskMonitorAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorAccessDenied
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorAccessDenied, ProgrammedTaskMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "programmedTaskMonitorAccessError",
        "event": "programmed task monitor access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of programmed task monitor access denied error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor access denied error"
    }
