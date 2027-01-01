"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.measureMonitorErrors.measureMonitorStorageErrors.failedRegisterMeasureMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterMeasureMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterMeasureMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterMeasureMonitor
    target = MeasureMonitorTarget()
    mothers = (FailedRegisterMonitor, MeasureMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "measureMonitorStorageError",
        "event": "failed register measure monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register measure monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register measure monitor error"
    }