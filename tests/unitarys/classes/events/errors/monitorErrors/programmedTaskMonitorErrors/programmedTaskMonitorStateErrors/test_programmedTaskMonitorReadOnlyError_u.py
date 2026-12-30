"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorReadOnlyError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorReadOnlyError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorReadOnlyError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorReadOnlyError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorReadOnlyError, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskMonitorStateError",
        "event": "programmed task monitor read only error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of programmed task monitor read only error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor read only error"
    }
