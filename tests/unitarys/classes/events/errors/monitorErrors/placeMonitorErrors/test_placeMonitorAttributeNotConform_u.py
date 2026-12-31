"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorAttributeNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorAttributeNotConform
    target = PlaceMonitorTarget()
    mothers = (MonitorAttributeNotConform, PlaceMonitorError)
    defaultValues = {
        "attributeName": "",
        "expectedType": "",
        "eventType": "placeMonitorError",
        "event": "place monitor attribute not conform",
        "eventCode": 422,
        "eventLevel": 2,
        "description": "instance of place monitor attribute not conform error",
        "classDescription": "class contained all basic information/functinality of a place monitor attribute not conform error"
    }