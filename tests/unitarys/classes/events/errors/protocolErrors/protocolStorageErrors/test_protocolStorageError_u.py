"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.protocolErrors.protocolStorageErrors.protocolStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolStorageError
    target = ProtocolTarget()
    mothers = (ClassStorageError, ProtocolError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "protocolStorageError",
        "event": "protocol storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of protocol storage error",
        "classDescription": "class contained all basic information/functinality of all protocol storage error of the core"
    }