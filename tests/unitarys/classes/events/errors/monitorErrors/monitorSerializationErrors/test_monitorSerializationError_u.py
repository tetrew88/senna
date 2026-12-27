"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorSerializationErrors.monitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorSerializationError
    target = MonitorTarget()
    mothers = (ClassSerializationError, MonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "monitorSerializationError",
        "event": "monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of monitor serialization error",
        "classDescription": "class contained all basic information/functinality of all monitor serialization error of the core"
    }
