"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.measureMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorStorageError
    target = MeasureMonitorTarget()
    mothers = (MonitorStorageError, MeasureMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "measureMonitorStorageError",
        "event": "measure monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of measure monitor storage error",
        "classDescription": "class contained all basic information/functinality of a measure monitor storage error"
    }