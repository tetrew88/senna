"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.sennaHostStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostStorageError
    target = SennaHostTarget()
    mothers = (HostStorageError, SennaHostError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "sennaHostStorageError",
        "event": "senna host storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna host storage error",
        "classDescription": "class contained all basic information/functinality of all senna host storage error of the core"
    }
