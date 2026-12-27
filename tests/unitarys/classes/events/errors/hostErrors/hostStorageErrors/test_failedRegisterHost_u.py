"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostStorageErrors.failedRegisterHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterHost
    target = HostTarget()
    mothers = (HostStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "hostStorageError",
        "event": "failed register host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register host error",
        "classDescription": "class contained all basic information/functinality of a failed register host error"
    }
