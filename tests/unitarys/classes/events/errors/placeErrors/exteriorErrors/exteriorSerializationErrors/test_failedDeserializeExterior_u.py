"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorSerializationErrors.failedDeserializeExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializeExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializeExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializeExterior
    target = ExteriorTarget()
    mothers = (FailedDeserializePlace, ExteriorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "exteriorSerializationError",
        "event": "failed deserialize exterior",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize exterior error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize exterior error"
    }