"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userSerializationErrors.failedDeserializeUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeUser
    target = UserTarget()
    mothers = (UserSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userSerializationError",
        "event": "failed deserialize user",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize user error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize user error"
    }
