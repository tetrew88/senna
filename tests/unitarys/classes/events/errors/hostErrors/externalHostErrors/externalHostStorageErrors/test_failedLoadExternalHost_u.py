"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.failedLoadExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadExternalHost
    target = ExternalHostTarget()
    mothers = (FailedLoadHost, ExternalHostStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "externalHostStorageError",
        "event": "failed load external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load external host error",
        "classDescription": "class contained all basic information/functinality of a failed load external host error"
    }
