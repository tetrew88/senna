"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.userRightErrors.userRightSerializationErrors.failedSerializeUserRight import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeUserRight_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeUserRight

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeUserRight
    target = UserRightTarget()
    mothers = (UserRightSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "userRightSerializationError",
        "event": "failed serialize user right",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize user right error",
        "classDescription": "class contained all basic information/functinality of a failed serialize user right error"
    }
