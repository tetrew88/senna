"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.failedUnregisterNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnregisterNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnregisterNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnregisterNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "networkClientStorageError",
        "event": "failed unregister network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unregister network client error",
        "classDescription": "class contained all basic information/functinality of a failed unregister network client error"
    }
