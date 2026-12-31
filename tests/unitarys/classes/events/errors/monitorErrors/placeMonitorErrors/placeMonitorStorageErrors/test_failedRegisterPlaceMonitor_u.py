"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStorageErrors.failedRegisterPlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterPlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterPlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterPlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedRegisterMonitor, PlaceMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "placeMonitorStorageError",
        "event": "failed register place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register place monitor error"
    }