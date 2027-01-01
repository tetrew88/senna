"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.failedLoadMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedLoadMonitor, MeasureMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "measureMonitorStorageError",
        "event": "failed load measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load measure monitor error"
    }