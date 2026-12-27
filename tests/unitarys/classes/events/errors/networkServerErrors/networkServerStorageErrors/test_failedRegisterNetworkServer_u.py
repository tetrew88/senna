"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedRegisterNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "networkServerStorageError",
        "event": "failed register network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register network server error",
        "classDescription": "class contained all basic information/functinality of a failed register network server error"
    }
