"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userMetadataErrors.failedUpdateUserSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateUserSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateUserSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateUserSourceName
    target = UserTarget()
    mothers = (UserMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "userMetadataError",
        "event": "failed update user source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update user source name error",
        "classDescription": "class contained all basic information/functinality of a failed update user source name error"
    }
