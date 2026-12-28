"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.externalProcessStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessStorageError
    target = ExternalProcessTarget()
    mothers = (ProcessStorageError, ExternalProcessError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "externalProcessStorageError",
        "event": "external process storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of external process storage error",
        "classDescription": "class contained all basic information/functinality of all external process storage error of the core"
    }
