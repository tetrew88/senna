"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerSerializationErrors.failedSerializeElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementManagerSerializationError",
        "event": "failed serialize element manager",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize element manager error",
        "classDescription": "class contained all basic information/functinality of a failed serialize element manager error"
    }