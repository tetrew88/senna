"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.classErrors.classSerializationErrors.failedSerializeClass import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeClass_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeClass

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeClass
    target = MainClassTarget()
    mothers = (ClassSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "classSerializationError",
        "event": "failed serialize class",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize class error",
        "classDescription": "class contained all basic information/functinality of a failed serialize class error"
    }
