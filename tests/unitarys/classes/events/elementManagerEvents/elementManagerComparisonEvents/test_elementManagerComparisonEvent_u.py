"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerComparisonEvents.elementManagerComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_elementManagerComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ElementManagerComparisonEvent
    target = ElementManagerTarget()
    mothers = (ClassComparisonEvent, ElementManagerEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementManagerComparisonEvent",
        "event": "element manager comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager comparison event",
        "classDescription": "class contained all basic information/functinality of an element manager comparison event"
    }