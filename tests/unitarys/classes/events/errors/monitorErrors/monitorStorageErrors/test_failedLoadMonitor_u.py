"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.failedLoadMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadMonitor
    target = MonitorTarget()
    mothers = (MonitorStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "monitorStorageError",
        "event": "failed load monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load monitor error",
        "classDescription": "class contained all basic information/functinality of a failed load monitor error"
    }
