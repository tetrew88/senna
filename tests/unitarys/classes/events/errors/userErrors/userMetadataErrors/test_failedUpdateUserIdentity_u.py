"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserIdentity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserIdentity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserIdentity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserIdentity
    target = UserTarget()
    mothers = (UserMetadataError,)
    defaultValues = {
        "metadataField": "identity",
        "modifiedKeys": [],
        "eventType": "userMetadataError",
        "event": "failed update user identity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user identity error",
        "classDescription": "class contained all basic information/functinality of a failed update user identity error"
    }
