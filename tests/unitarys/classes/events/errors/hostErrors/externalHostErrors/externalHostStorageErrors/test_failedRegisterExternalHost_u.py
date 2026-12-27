"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.failedRegisterExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterExternalHost
    target = ExternalHostTarget()
    mothers = (FailedRegisterHost, ExternalHostStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "externalHostStorageError",
        "event": "failed register external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register external host error",
        "classDescription": "class contained all basic information/functinality of a failed register external host error"
    }
