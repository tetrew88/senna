"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.failedRegisterMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterMonitor
    target = MonitorTarget()
    mothers = (MonitorStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "monitorStorageError",
        "event": "failed register monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register monitor error",
        "classDescription": "class contained all basic information/functinality of a failed register monitor error"
    }
