"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.externalHostStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalHostStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalHostStorageError
    target = ExternalHostTarget()
    mothers = (HostStorageError, ExternalHostError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "externalHostStorageError",
        "event": "external host storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external host storage error",
        "classDescription": "class contained all basic information/functinality of all external host storage error of the core"
    }
