"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedUnregisterPlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterPlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterPlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterPlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedUnregisterMonitor, PlaceMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "placeMonitorStorageError",
        "event": "failed unregister place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister place monitor error"
    }