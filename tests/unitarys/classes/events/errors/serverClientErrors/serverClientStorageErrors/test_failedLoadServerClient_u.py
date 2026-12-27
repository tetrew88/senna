"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedLoadServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadServerClient
    target = ServerClientTarget()
    mothers = (ServerClientStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "serverClientStorageError",
        "event": "failed load server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load server client error",
        "classDescription": "class contained all basic information/functinality of a failed load server client error"
    }
