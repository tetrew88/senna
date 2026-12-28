"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStorageErrors.failedUnregisterExternalProcess import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterExternalProcess_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterExternalProcess

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterExternalProcess
    target = ExternalProcessTarget()
    mothers = (FailedUnregisterProcess, ExternalProcessStorageError)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "externalProcessStorageError",
        "event": "failed unregister external process",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister external process error",
        "classDescription": "class contained all basic information/functinality of a failed unregister external process error"
    }
