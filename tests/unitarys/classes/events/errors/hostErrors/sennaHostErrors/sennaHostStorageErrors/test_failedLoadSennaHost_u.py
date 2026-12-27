"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedLoadSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadSennaHost
    target = SennaHostTarget()
    mothers = (FailedLoadHost, SennaHostStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "sennaHostStorageError",
        "event": "failed load senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load senna host error",
        "classDescription": "class contained all basic information/functinality of a failed load senna host error"
    }
