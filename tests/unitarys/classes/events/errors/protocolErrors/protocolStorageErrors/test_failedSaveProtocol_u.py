"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedSaveProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveProtocol
    target = ProtocolTarget()
    mothers = (ProtocolStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "protocolStorageError",
        "event": "failed save protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save protocol error",
        "classDescription": "class contained all basic information/functinality of a failed save protocol error"
    }