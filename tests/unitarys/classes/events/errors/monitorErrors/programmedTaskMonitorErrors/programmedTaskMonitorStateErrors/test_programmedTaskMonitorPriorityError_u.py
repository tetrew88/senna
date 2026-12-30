"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorPriorityError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorPriorityError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorPriorityError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorPriorityError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorPriorityError, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "3",
        "eventType": "programmedTaskMonitorStateError",
        "event": "programmed task monitor priority error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of programmed task monitor priority error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor priority error"
    }
