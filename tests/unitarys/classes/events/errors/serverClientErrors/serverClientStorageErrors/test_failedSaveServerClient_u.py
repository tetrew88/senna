"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedSaveServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveServerClient
    target = ServerClientTarget()
    mothers = (ServerClientStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "serverClientStorageError",
        "event": "failed save server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save server client error",
        "classDescription": "class contained all basic information/functinality of a failed save server client error"
    }
