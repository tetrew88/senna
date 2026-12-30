"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.failedInspectProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedInspectMonitor, ProgrammedTaskMonitorAccessError)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "programmedTaskMonitorAccessError",
        "event": "failed inspect programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed inspect programmed task monitor error"
    }
