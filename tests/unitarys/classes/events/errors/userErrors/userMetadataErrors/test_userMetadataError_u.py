"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.userMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserMetadataError
    target = UserTarget()
    mothers = (ClassMetadataError, UserError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "userMetadataError",
        "event": "user metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user metadata error",
        "classDescription": "class contained all basic information/functinality of all user metadata error of the core"
    }
