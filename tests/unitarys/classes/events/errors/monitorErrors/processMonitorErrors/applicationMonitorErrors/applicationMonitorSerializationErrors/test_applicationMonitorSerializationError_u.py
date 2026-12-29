"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorSerializationErrors.applicationMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorSerializationError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorSerializationError, ApplicationMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationMonitorSerializationError",
        "event": "application monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application monitor serialization error",
        "classDescription": "class contained all basic information/functinality of an application monitor serialization error"
    }
