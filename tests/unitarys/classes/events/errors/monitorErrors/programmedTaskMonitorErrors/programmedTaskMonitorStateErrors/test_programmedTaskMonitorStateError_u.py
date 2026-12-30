"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorStateError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorStateError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorStateError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorStateError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorStateError, ProgrammedTaskMonitorError)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskMonitorStateError",
        "event": "programmed task monitor state error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor state error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor state error"
    }
