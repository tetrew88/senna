"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedLoadPlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadPlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadPlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadPlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedLoadMonitor, PlaceMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "placeMonitorStorageError",
        "event": "failed load place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load place monitor error"
    }