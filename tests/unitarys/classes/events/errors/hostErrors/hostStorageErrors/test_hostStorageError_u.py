"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.hostStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostStorageError
    target = HostTarget()
    mothers = (ClassStorageError, HostError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "hostStorageError",
        "event": "host storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of host storage error",
        "classDescription": "class contained all basic information/functinality of all host storage error of the core"
    }
