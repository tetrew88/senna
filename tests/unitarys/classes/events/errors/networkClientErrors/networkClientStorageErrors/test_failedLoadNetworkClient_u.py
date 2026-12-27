"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.failedLoadNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLoadNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLoadNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLoadNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "networkClientStorageError",
        "event": "failed load network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed load network client error",
        "classDescription": "class contained all basic information/functinality of a failed load network client error"
    }
