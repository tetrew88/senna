"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.failedSaveExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveExternalHost
    target = ExternalHostTarget()
    mothers = (FailedSaveHost, ExternalHostStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "externalHostStorageError",
        "event": "failed save external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save external host error",
        "classDescription": "class contained all basic information/functinality of a failed save external host error"
    }
