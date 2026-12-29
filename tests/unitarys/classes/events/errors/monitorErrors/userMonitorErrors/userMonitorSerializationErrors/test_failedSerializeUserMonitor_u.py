"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorSerializationErrors.failedSerializeUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedSerializeMonitor, UserMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userMonitorSerializationError",
        "event": "failed serialize user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize user monitor error"
    }
