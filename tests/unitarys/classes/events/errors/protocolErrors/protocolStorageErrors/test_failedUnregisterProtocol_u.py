"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedUnregisterProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterProtocol
    target = ProtocolTarget()
    mothers = (ProtocolStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "protocolStorageError",
        "event": "failed unregister protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister protocol error",
        "classDescription": "class contained all basic information/functinality of a failed unregister protocol error"
    }