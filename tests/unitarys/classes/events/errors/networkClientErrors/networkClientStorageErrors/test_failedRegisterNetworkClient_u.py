"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientStorageErrors.failedRegisterNetworkClient import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRegisterNetworkClient_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRegisterNetworkClient

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRegisterNetworkClient
    target = NetworkClientTarget()
    mothers = (NetworkClientStorageError,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "networkClientStorageError",
        "event": "failed register network client",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed register network client error",
        "classDescription": "class contained all basic information/functinality of a failed register network client error"
    }
