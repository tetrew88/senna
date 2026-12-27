"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.networkClientStorageError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientStorageError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientStorageError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientStorageError
    target = NetworkClientTarget()
    mothers = (ClassStorageError, NetworkClientError)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "networkClientStorageError",
        "event": "network client storage error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network client storage error",
        "classDescription": "class contained all basic information/functinality of all network client storage error of the core"
    }
