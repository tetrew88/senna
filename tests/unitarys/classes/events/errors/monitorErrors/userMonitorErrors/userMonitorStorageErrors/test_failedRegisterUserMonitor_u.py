"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.failedRegisterUserMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterUserMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterUserMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterUserMonitor
    target = UserMonitorTarget()
    mothers = (FailedRegisterMonitor, UserMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "userMonitorStorageError",
        "event": "failed register user monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register user monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register user monitor error"
    }
