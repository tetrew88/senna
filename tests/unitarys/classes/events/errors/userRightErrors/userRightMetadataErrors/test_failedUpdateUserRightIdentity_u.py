"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserRightIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserRightIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserRightIdentity
    target = UserRightTarget()
    mothers = (UserRightMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "userRightMetadataError",
        "event": "failed update user right identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user right identity error",
        "classDescription": "class contained all basic information/functinality of a failed update user right identity error"
    }
