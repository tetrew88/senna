"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.userRightMetadataError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightMetadataError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightMetadataError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightMetadataError
    target = UserRightTarget()
    mothers = (ClassMetadataError, UserRightError)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "userRightMetadataError",
        "event": "user right metadata error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user right metadata error",
        "classDescription": "class contained all basic information/functinality of all user right metadata error of the core"
    }
