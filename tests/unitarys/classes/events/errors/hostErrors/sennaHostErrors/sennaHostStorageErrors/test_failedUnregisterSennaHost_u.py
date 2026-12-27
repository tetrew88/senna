"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedUnregisterSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterSennaHost
    target = SennaHostTarget()
    mothers = (FailedUnregisterHost, SennaHostStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "sennaHostStorageError",
        "event": "failed unregister senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister senna host error",
        "classDescription": "class contained all basic information/functinality of a failed unregister senna host error"
    }
