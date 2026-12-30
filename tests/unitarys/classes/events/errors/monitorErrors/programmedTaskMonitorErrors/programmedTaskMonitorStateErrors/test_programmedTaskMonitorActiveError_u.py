"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorActiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorActiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorActiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorActiveError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorActiveError, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskMonitorStateError",
        "event": "programmed task monitor active error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of programmed task monitor active error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor active error"
    }
