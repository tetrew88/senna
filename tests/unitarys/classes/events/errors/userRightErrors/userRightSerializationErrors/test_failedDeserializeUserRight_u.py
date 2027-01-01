"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightSerializationErrors.failedDeserializeUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeUserRight
    target = UserRightTarget()
    mothers = (UserRightSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userRightSerializationError",
        "event": "failed deserialize user right",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize user right error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize user right error"
    }
