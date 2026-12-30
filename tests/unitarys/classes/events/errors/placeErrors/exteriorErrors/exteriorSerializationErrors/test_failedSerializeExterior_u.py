"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorSerializationErrors.failedSerializeExterior import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializeExterior_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializeExterior

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializeExterior
    target = ExteriorTarget()
    mothers = (FailedSerializePlace, ExteriorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "exteriorSerializationError",
        "event": "failed serialize exterior",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize exterior error",
        "classDescription": "class contained all basic information/functinality of a failed serialize exterior error"
    }