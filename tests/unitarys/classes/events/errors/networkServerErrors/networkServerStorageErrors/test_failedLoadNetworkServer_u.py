"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.failedLoadNetworkServer import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadNetworkServer_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadNetworkServer

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadNetworkServer
    target = NetworkServerTarget()
    mothers = (NetworkServerStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "networkServerStorageError",
        "event": "failed load network server",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load network server error",
        "classDescription": "class contained all basic information/functinality of a failed load network server error"
    }
