"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedSaveHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveHost
    target = HostTarget()
    mothers = (HostStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "hostStorageError",
        "event": "failed save host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save host error",
        "classDescription": "class contained all basic information/functinality of a failed save host error"
    }
