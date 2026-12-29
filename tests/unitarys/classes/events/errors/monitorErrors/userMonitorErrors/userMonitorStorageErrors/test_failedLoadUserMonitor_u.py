"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedLoadUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedLoadMonitor, UserMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "userMonitorStorageError",
        "event": "failed load user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load user monitor error"
    }
