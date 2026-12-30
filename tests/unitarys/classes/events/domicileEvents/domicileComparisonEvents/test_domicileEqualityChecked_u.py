"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileComparisonEvents.domicileEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_domicileEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the DomicileEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = DomicileEqualityChecked
    target = DomicileTarget()
    mothers = (DomicileComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileComparisonEvent",
        "event": "domicile equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile equality checked event",
        "classDescription": "class contained all basic information/functinality of a domicile equality checked event"
    }