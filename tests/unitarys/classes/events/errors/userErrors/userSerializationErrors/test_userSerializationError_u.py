"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userErrors.userSerializationErrors.userSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserSerializationError
    target = UserTarget()
    mothers = (ClassSerializationError, UserError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userSerializationError",
        "event": "user serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user serialization error",
        "classDescription": "class contained all basic information/functinality of all user serialization error of the core"
    }
