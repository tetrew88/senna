"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.programmedTaskMonitorLifeCycleError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorLifeCycleError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorLifeCycleError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorLifeCycleError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorLifeCycleError, ProgrammedTaskMonitorError)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleError",
        "event": "programmed task monitor life cycle error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task monitor life cycle error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor life cycle error"
    }
