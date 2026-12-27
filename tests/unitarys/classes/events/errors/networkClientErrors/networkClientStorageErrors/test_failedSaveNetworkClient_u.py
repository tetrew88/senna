"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.failedSaveNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSaveNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSaveNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSaveNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "networkClientStorageError",
        "event": "failed save network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed save network client error",
        "classDescription": "class contained all basic information/functinality of a failed save network client error"
    }
