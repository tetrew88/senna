"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.failedSaveMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedSaveMonitor, MeasureMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "measureMonitorStorageError",
        "event": "failed save measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save measure monitor error"
    }