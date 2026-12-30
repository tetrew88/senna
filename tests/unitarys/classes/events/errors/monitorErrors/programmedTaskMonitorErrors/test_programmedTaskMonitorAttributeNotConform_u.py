"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorAttributeNotConform
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorAttributeNotConform, ProgrammedTaskMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "programmedTaskMonitorError",
        "event": "programmed task monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of programmed task monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor attribute not conform error"
    }
