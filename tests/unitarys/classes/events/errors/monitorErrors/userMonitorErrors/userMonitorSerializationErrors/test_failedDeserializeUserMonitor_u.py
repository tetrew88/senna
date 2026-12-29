"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorSerializationErrors.failedDeserializeUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedDeserializeMonitor, UserMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userMonitorSerializationError",
        "event": "failed deserialize user monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize user monitor error"
    }
