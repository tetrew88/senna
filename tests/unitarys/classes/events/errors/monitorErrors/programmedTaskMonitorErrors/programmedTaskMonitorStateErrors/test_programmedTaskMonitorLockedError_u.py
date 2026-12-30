"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorLockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorLockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorLockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorLockedError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorLockedError, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskMonitorStateError",
        "event": "programmed task monitor locked error",
        "eventCode": 423,
        "eventLevel": 2,
        "description": "instance of programmed task monitor locked error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor locked error"
    }
