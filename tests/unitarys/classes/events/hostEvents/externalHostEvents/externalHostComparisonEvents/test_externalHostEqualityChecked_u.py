"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostComparisonEvents.externalHostEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_externalHostEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ExternalHostEqualityChecked
    target = ExternalHostTarget()
    mothers = (HostEqualityChecked, ExternalHostComparisonEvent)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalHostComparisonEvent",
        "event": "external host equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host equality checked event",
        "classDescription": "class contained all basic information/functinality of an external host equality checked event"
    }
