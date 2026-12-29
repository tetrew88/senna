"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserExtraData import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserExtraData_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserExtraData

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserExtraData
    target = UserTarget()
    mothers = (UserMetadataError,)
    defaultValues = {
        "metadataField": "extraData",
        "modifiedKeys": [],
        "eventType": "userMetadataError",
        "event": "failed update user extra data",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user extra data error",
        "classDescription": "class contained all basic information/functinality of a failed update user extra data error"
    }
