"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorSerializationErrors.failedDeserializePlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDeserializePlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDeserializePlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDeserializePlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedDeserializeMonitor, PlaceMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeMonitorSerializationError",
        "event": "failed deserialize place monitor",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of failed deserialize place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed deserialize place monitor error"
    }