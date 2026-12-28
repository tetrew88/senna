"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedSaveExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedSaveProcess, ExternalProcessStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "externalProcessStorageError",
        "event": "failed save external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save external process error",
        "classDescription": "class contained all basic information/functinality of a failed save external process error"
    }
