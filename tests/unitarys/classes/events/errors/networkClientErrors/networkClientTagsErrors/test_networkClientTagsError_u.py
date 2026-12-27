"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkClientErrors.networkClientTagsErrors.networkClientTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientTagsError
    target = NetworkClientTarget()
    mothers = (ClassTagsError, NetworkClientError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "networkClientTagsError",
        "event": "network client tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network client tags error",
        "classDescription": "class contained all basic information/functinality of all network client tags error of the core"
    }
