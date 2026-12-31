"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.placeMonitorErrors.placeMonitorStateErrors.failedCheckPlaceMonitorConformity import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCheckPlaceMonitorConformity_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCheckPlaceMonitorConformity

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCheckPlaceMonitorConformity
    target = PlaceMonitorTarget()
    mothers = (FailedCheckMonitorConformity, PlaceMonitorStateError)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeMonitorStateError",
        "event": "failed check place monitor conformity",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed check place monitor conformity error",
        "classDescription": "class contained all basic information/functinality of a failed check place monitor conformity error"
    }