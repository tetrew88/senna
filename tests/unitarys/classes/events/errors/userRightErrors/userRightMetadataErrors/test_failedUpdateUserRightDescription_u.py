"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightDescription import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserRightDescription_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserRightDescription

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserRightDescription
    target = UserRightTarget()
    mothers = (UserRightMetadataError,)
    defaultValues = {
        "metadataField": "description",
        "modifiedKeys": ['description'],
        "eventType": "userRightMetadataError",
        "event": "failed update user right description",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user right description error",
        "classDescription": "class contained all basic information/functinality of a failed update user right description error"
    }
