"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorSerializationErrors.userMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorSerializationError
    target = UserMonitorTarget()
    mothers = (MonitorSerializationError, UserMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userMonitorSerializationError",
        "event": "user monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a user monitor serialization error"
    }
