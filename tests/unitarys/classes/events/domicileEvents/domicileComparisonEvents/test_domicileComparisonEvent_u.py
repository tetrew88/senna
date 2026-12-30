"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileComparisonEvents.domicileComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_domicileComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the DomicileComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = DomicileComparisonEvent
    target = DomicileTarget()
    mothers = (ClassComparisonEvent, DomicileEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileComparisonEvent",
        "event": "domicile comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile comparison event",
        "classDescription": "class contained all basic information/functinality of a domicile comparison event"
    }