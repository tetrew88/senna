"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedChangeProgrammedTaskMonitorPriority import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedChangeProgrammedTaskMonitorPriority_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedChangeProgrammedTaskMonitorPriority

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedChangeProgrammedTaskMonitorPriority
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedChangeMonitorPriority, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "programmedTaskMonitorStateError",
        "event": "failed change programmed task monitor priority",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed change programmed task monitor priority error",
        "classDescription": "class contained all basic information/functinality of a failed change programmed task monitor priority error"
    }
