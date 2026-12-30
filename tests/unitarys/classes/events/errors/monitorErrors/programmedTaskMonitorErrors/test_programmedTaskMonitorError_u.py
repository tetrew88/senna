"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorError
    target = ProgrammedTaskMonitorTarget()
    mothers = (ProgrammedTaskMonitorEvent, MonitorError)
    defaultValues = {
        "eventType": "programmedTaskMonitorError",
        "event": "programmed task monitor error",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of all programmed task monitor error of the core"
    }
