"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorInactiveError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorInactiveError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorInactiveError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorInactiveError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorInactiveError, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskMonitorStateError",
        "event": "programmed task monitor inactive error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of programmed task monitor inactive error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor inactive error"
    }
