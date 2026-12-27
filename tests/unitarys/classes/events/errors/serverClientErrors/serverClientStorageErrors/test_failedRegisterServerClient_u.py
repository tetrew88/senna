"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientStorageErrors.failedRegisterServerClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterServerClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterServerClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterServerClient
    target = ServerClientTarget()
    mothers = (ServerClientStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "serverClientStorageError",
        "event": "failed register server client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register server client error",
        "classDescription": "class contained all basic information/functinality of a failed register server client error"
    }
