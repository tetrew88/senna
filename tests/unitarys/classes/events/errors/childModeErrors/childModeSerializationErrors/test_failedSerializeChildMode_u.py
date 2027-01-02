"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.childModeErrors.childModeSerializationErrors.failedSerializeChildMode import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeChildMode_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeChildMode

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeChildMode
    target = ChildModeTarget()
    mothers = (ChildModeSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "childModeSerializationError",
        "event": "failed serialize child mode",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize child mode error",
        "classDescription": "class contained all basic information/functinality of a failed serialize child mode error"
    }
