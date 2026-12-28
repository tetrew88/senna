"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedLoadExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedLoadProcess, ExternalProcessStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "externalProcessStorageError",
        "event": "failed load external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load external process error",
        "classDescription": "class contained all basic information/functinality of a failed load external process error"
    }
