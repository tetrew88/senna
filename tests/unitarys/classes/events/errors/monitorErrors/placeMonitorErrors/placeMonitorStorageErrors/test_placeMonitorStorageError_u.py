"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.placeMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorStorageError
    target = PlaceMonitorTarget()
    mothers = (MonitorStorageError, PlaceMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "placeMonitorStorageError",
        "event": "place monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place monitor storage error",
        "classDescription": "class contained all basic information/functinality of a place monitor storage error"
    }