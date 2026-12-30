"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.programmedTaskMonitorExpiredError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorExpiredError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorExpiredError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorExpiredError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorExpiredError, ProgrammedTaskMonitorLifeCycleError)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleError",
        "event": "programmed task monitor expired error",
        "eventCode": 410,
        "eventLevel": 2,
        "description": "instance of programmed task monitor expired error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor expired error"
    }
