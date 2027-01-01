"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightMetadataErrors.failedUpdateUserRightExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserRightExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserRightExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserRightExtraData
    target = UserRightTarget()
    mothers = (UserRightMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "userRightMetadataError",
        "event": "failed update user right extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user right extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update user right extra data error"
    }
