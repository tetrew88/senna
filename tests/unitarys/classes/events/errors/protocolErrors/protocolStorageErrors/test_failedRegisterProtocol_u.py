"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.failedRegisterProtocol import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterProtocol_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterProtocol

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterProtocol
    target = ProtocolTarget()
    mothers = (ProtocolStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "protocolStorageError",
        "event": "failed register protocol",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register protocol error",
        "classDescription": "class contained all basic information/functinality of a failed register protocol error"
    }