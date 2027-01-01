"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightSerializationErrors.userRightSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_userRightSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the UserRightSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = UserRightSerializationError
    target = UserRightTarget()
    mothers = (ClassSerializationError, UserRightError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userRightSerializationError",
        "event": "user right serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of user right serialization error",
        "classDescription": "class contained all basic information/functinality of all user right serialization error of the core"
    }
