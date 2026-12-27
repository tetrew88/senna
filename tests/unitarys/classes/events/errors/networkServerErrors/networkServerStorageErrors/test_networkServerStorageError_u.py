"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerStorageErrors.networkServerStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerStorageError
    target = NetworkServerTarget()
    mothers = (ClassStorageError, NetworkServerError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "networkServerStorageError",
        "event": "network server storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network server storage error",
        "classDescription": "class contained all basic information/functinality of all network server storage error of the core"
    }
