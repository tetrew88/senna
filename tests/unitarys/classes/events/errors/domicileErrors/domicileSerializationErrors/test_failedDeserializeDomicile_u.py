"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileSerializationErrors.failedDeserializeDomicile import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeDomicile_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeDomicile

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeDomicile
    target = DomicileTarget()
    mothers = (DomicileSerializationError,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "domicileSerializationError",
        "event": "failed deserialize domicile",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize domicile error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize domicile error"
    }