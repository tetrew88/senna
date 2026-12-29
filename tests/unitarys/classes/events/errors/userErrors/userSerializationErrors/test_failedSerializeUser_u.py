"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userSerializationErrors.failedSerializeUser import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeUser_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeUser

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeUser
    target = UserTarget()
    mothers = (UserSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userSerializationError",
        "event": "failed serialize user",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize user error",
        "classDescription": "class contained all basic information/functinality of a failed serialize user error"
    }
