"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedLoadProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadProtocol
    target = ProtocolTarget()
    mothers = (ProtocolStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "protocolStorageError",
        "event": "failed load protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load protocol error",
        "classDescription": "class contained all basic information/functinality of a failed load protocol error"
    }