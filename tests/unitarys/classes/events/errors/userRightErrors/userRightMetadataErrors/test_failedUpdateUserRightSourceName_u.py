"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserRightSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserRightSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserRightSourceName
    target = UserRightTarget()
    mothers = (UserRightMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "userRightMetadataError",
        "event": "failed update user right source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user right source name error",
        "classDescription": "class contained all basic information/functinality of a failed update user right source name error"
    }
