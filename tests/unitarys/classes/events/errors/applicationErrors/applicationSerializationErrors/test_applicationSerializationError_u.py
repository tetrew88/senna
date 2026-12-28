"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationSerializationErrors.applicationSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationSerializationError
    target = ApplicationTarget()
    mothers = (ClassSerializationError, ApplicationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationSerializationError",
        "event": "application serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of application serialization error",
        "classDescription": "class contained all basic information/functinality of all application serialization error of the core"
    }
