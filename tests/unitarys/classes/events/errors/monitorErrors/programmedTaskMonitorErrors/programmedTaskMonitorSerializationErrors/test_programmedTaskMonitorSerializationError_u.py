"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorSerializationErrors.programmedTaskMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorSerializationError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorSerializationError, ProgrammedTaskMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "programmedTaskMonitorSerializationError",
        "event": "programmed task monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of programmed task monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor serialization error"
    }
