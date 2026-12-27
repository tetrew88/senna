"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.sennaHostErrors.sennaHostStorageErrors.failedRegisterSennaHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterSennaHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterSennaHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterSennaHost
    target = SennaHostTarget()
    mothers = (FailedRegisterHost, SennaHostStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "sennaHostStorageError",
        "event": "failed register senna host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register senna host error",
        "classDescription": "class contained all basic information/functinality of a failed register senna host error"
    }
