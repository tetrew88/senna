"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.failedUnregisterExternalHost import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterExternalHost_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterExternalHost

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterExternalHost
    target = ExternalHostTarget()
    mothers = (FailedUnregisterHost, ExternalHostStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "externalHostStorageError",
        "event": "failed unregister external host",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister external host error",
        "classDescription": "class contained all basic information/functinality of a failed unregister external host error"
    }
