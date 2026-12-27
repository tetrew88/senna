"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedSaveNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "networkServerStorageError",
        "event": "failed save network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save network server error",
        "classDescription": "class contained all basic information/functinality of a failed save network server error"
    }
