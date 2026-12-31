"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorSerializationErrors.failedSerializePlaceMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedSerializePlaceMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedSerializePlaceMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedSerializePlaceMonitor
    target = PlaceMonitorTarget()
    mothers = (FailedSerializeMonitor, PlaceMonitorSerializationError)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "placeMonitorSerializationError",
        "event": "failed serialize place monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed serialize place monitor error",
        "classDescription": "class contained all basic information/functinality of a failed serialize place monitor error"
    }