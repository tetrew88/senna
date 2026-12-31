"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedSavePlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSavePlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSavePlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSavePlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedSaveMonitor, PlaceMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "placeMonitorStorageError",
        "event": "failed save place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save place monitor error"
    }