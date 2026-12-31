"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorNotConform import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorNotConform_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorNotConform

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorNotConform
    target = PlaceMonitorTarget()
    mothers = (MonitorNotConform, PlaceMonitorError)
    defaultValues = {
        "eventType": "placeMonitorError",
        "event": "place monitor not conform",
        "eventCode": 422,
        "eventLevel": 3,
        "description": "instance of place monitor not conform error",
        "classDescription": "class contained all basic information/functinality of a place monitor not conform error"
    }