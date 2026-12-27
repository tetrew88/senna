"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedSaveSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveSennaHost
    target = SennaHostTarget()
    mothers = (FailedSaveHost, SennaHostStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "sennaHostStorageError",
        "event": "failed save senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save senna host error",
        "classDescription": "class contained all basic information/functinality of a failed save senna host error"
    }
