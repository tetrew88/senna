"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAccessErrors.programmedTaskMonitorAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorAccessError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorAccessError, ProgrammedTaskMonitorError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "programmedTaskMonitorAccessError",
        "event": "programmed task monitor access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of programmed task monitor access error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor access error"
    }
