"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorStorageErrors.userMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMonitorStorageError
    target = UserMonitorTarget()
    mothers = (MonitorStorageError, UserMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "userMonitorStorageError",
        "event": "user monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user monitor storage error",
        "classDescription": "class contained all basic information/functinality of a user monitor storage error"
    }
