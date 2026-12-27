"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedUnregisterHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterHost
    target = HostTarget()
    mothers = (HostStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "hostStorageError",
        "event": "failed unregister host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister host error",
        "classDescription": "class contained all basic information/functinality of a failed unregister host error"
    }
