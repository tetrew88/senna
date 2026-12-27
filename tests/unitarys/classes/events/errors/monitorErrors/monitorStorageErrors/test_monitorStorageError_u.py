"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorStorageErrors.monitorStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_monitorStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MonitorStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MonitorStorageError
    target = MonitorTarget()
    mothers = (ClassStorageError, MonitorError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "monitorStorageError",
        "event": "monitor storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of monitor storage error",
        "classDescription": "class contained all basic information/functinality of all monitor storage error of the core"
    }
