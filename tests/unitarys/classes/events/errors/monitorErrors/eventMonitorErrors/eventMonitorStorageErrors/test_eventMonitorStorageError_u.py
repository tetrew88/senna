"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.eventMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventMonitorStorageError
    target = EventMonitorTarget()
    mothers = (MonitorStorageError, EventMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "eventMonitorStorageError",
        "event": "event monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event monitor storage error",
        "classDescription": "class contained all basic information/functinality of an event monitor storage error"
    }
