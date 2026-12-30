"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileSerializationErrors.failedSerializeDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeDomicile
    target = DomicileTarget()
    mothers = (DomicileSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileSerializationError",
        "event": "failed serialize domicile",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize domicile error",
        "classDescription": "class contained all basic information/functinality of a failed serialize domicile error"
    }