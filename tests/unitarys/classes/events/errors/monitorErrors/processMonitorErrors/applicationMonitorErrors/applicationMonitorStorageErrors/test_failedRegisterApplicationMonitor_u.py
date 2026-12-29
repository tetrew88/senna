"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorStorageErrors.failedRegisterApplicationMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterApplicationMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterApplicationMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterApplicationMonitor
    target = ApplicationMonitorTarget()
    mothers = (FailedRegisterProcessMonitor, ApplicationMonitorStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "applicationMonitorStorageError",
        "event": "failed register application monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register application monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register application monitor error"
    }
