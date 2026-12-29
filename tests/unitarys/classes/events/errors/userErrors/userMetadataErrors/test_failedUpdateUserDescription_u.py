"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserDescription
    target = UserTarget()
    mothers = (UserMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "userMetadataError",
        "event": "failed update user description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user description error",
        "classDescription": "class contained all basic information/functinality of a failed update user description error"
    }
