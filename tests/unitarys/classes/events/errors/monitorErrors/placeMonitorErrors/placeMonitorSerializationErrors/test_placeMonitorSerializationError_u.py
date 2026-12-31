"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorSerializationErrors.placeMonitorSerializationError import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorSerializationError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorSerializationError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorSerializationError
    target = PlaceMonitorTarget()
    mothers = (MonitorSerializationError, PlaceMonitorError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeMonitorSerializationError",
        "event": "place monitor serialization error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of place monitor serialization error",
        "classDescription": "class contained all basic information/functinality of a place monitor serialization error"
    }