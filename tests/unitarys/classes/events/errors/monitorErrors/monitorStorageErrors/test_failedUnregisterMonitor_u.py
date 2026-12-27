"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.failedUnregisterMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterMonitor
    target = MonitorTarget()
    mothers = (MonitorStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "monitorStorageError",
        "event": "failed unregister monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unregister monitor error"
    }
