"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processStorageErrors.processStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_processStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessStorageError
    target = ProcessTarget()
    mothers = (ClassStorageError, ProcessError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "processStorageError",
        "event": "process storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of process storage error",
        "classDescription": "class contained all basic information/functinality of all process storage error of the core"
    }
