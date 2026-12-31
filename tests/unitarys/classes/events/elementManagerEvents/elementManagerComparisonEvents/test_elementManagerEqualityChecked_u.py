"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerComparisonEvents.elementManagerEqualityChecked import *
from tests.commons.commonOperationTests_u import *

class Test_elementManagerEqualityChecked_u(CommonEqualityTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerEqualityChecked

            heritage:
                CommonEqualityTests_u
    """

    eventClass = ElementManagerEqualityChecked
    target = ElementManagerTarget()
    mothers = (ElementManagerComparisonEvent,)
    defaultValues = {
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementManagerComparisonEvent",
        "event": "element manager equality checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager equality checked event",
        "classDescription": "class contained all basic information/functinality of an element manager equality checked event"
    }