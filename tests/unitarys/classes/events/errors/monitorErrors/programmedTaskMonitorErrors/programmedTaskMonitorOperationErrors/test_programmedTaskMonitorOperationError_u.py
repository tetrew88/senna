"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorOperationErrors.programmedTaskMonitorOperationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorOperationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorOperationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorOperationError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorOperationError, ProgrammedTaskMonitorError)
    defaultValues = {
        "monitorAction": "",
        "eventType": "programmedTaskMonitorOperationError",
        "event": "programmed task monitor operation error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor operation error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor operation error"
    }
