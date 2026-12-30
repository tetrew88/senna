"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorSerializationErrors.exteriorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorSerializationError
    target = ExteriorTarget()
    mothers = (PlaceSerializationError, ExteriorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "exteriorSerializationError",
        "event": "exterior serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of exterior serialization error",
        "classDescription": "class contained all basic information/functinality of all exterior serialization error of the core"
    }