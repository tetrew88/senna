"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorNotConform
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorNotConform, ProgrammedTaskMonitorError)
    defaultValues = {
        "eventType": "programmedTaskMonitorError",
        "event": "programmed task monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of programmed task monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor not conform error"
    }
