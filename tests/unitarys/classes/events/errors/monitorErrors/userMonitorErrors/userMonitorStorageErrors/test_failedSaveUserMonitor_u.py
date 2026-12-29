"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedSaveUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedSaveMonitor, UserMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "userMonitorStorageError",
        "event": "failed save user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed save user monitor error"
    }
