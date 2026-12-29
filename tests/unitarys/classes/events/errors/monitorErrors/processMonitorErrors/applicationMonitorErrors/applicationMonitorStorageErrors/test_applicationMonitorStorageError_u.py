"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.applicationMonitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationMonitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationMonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationMonitorStorageError
    target = ApplicationMonitorTarget()
    mothers = (ProcessMonitorStorageError, ApplicationMonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "applicationMonitorStorageError",
        "event": "application monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application monitor storage error",
        "classDescription": "class contained all basic information/functinality of an application monitor storage error"
    }
