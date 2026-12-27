"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.networkServerErrors.networkServerTagsErrors.networkServerTagsError import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerTagsError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerTagsError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerTagsError
    target = NetworkServerTarget()
    mothers = (ClassTagsError, NetworkServerError)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "networkServerTagsError",
        "event": "network server tags error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of network server tags error",
        "classDescription": "class contained all basic information/functinality of all network server tags error of the core"
    }
