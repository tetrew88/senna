"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.eventMonitorErrors.eventMonitorStorageErrors.failedRegisterEventMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterEventMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterEventMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterEventMonitor
    target = EventMonitorTarget()
    mothers = (FailedRegisterMonitor, EventMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "eventMonitorStorageError",
        "event": "failed register event monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register event monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register event monitor error"
    }
