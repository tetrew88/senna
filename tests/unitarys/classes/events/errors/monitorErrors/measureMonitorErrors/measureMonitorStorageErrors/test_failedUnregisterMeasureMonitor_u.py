"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.failedUnregisterMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedUnregisterMonitor, MeasureMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "measureMonitorStorageError",
        "event": "failed unregister measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister measure monitor error"
    }