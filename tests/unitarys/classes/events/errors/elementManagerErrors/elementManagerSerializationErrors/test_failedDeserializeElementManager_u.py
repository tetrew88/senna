"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerSerializationErrors.failedDeserializeElementManager import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeElementManager_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeElementManager

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeElementManager
    target = ElementManagerTarget()
    mothers = (ElementManagerSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "elementManagerSerializationError",
        "event": "failed deserialize element manager",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize element manager error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize element manager error"
    }