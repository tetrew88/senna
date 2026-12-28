"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessStorageErrors.sennaProcessStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessStorageError
    target = SennaProcessTarget()
    mothers = (ProcessStorageError, SennaProcessError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "sennaProcessStorageError",
        "event": "senna process storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of senna process storage error",
        "classDescription": "class contained all basic information/functinality of all senna process storage error of the core"
    }
