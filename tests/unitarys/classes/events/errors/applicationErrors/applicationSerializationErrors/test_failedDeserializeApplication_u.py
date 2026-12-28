"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationSerializationErrors.failedDeserializeApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeApplication
    target = ApplicationTarget()
    mothers = (ApplicationSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationSerializationError",
        "event": "failed deserialize application",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize application error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize application error"
    }
