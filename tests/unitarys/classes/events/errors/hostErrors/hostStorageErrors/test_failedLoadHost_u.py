"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedLoadHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadHost
    target = HostTarget()
    mothers = (HostStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "hostStorageError",
        "event": "failed load host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load host error",
        "classDescription": "class contained all basic information/functinality of a failed load host error"
    }
