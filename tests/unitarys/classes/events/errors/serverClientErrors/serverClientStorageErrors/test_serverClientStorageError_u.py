"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.serverClientStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_serverClientStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ServerClientStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ServerClientStorageError
    target = ServerClientTarget()
    mothers = (ClassStorageError, ServerClientError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "serverClientStorageError",
        "event": "server client storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of server client storage error",
        "classDescription": "class contained all basic information/functinality of all server client storage error of the core"
    }
