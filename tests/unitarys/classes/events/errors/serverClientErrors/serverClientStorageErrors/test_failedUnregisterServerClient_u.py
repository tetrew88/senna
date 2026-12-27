"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedUnregisterServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterServerClient
    target = ServerClientTarget()
    mothers = (ServerClientStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "serverClientStorageError",
        "event": "failed unregister server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister server client error",
        "classDescription": "class contained all basic information/functinality of a failed unregister server client error"
    }
