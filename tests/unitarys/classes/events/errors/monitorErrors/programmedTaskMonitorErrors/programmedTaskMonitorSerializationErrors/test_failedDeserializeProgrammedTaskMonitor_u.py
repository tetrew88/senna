"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorSerializationErrors.failedDeserializeProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedDeserializeMonitor, ProgrammedTaskMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskMonitorSerializationError",
        "event": "failed deserialize programmed task monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize programmed task monitor error"
    }
