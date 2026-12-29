"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedUnregisterUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedUnregisterMonitor, UserMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "userMonitorStorageError",
        "event": "failed unregister user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister user monitor error"
    }
