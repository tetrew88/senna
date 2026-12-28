"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedRegisterExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedRegisterProcess, ExternalProcessStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "externalProcessStorageError",
        "event": "failed register external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register external process error",
        "classDescription": "class contained all basic information/functinality of a failed register external process error"
    }
