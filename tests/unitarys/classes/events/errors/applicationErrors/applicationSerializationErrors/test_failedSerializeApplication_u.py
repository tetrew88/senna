"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.applicationErrors.applicationSerializationErrors.failedSerializeApplication import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeApplication_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeApplication

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeApplication
    target = ApplicationTarget()
    mothers = (ApplicationSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "applicationSerializationError",
        "event": "failed serialize application",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize application error",
        "classDescription": "class contained all basic information/functinality of a failed serialize application error"
    }
