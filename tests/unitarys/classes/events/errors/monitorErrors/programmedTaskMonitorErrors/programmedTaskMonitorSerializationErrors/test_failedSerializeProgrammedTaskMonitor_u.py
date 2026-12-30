"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorSerializationErrors.failedSerializeProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedSerializeMonitor, ProgrammedTaskMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskMonitorSerializationError",
        "event": "failed serialize programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize programmed task monitor error"
    }
