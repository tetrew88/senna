"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedUnregisterNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "networkServerStorageError",
        "event": "failed unregister network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister network server error",
        "classDescription": "class contained all basic information/functinality of a failed unregister network server error"
    }
