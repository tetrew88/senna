"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationComparisonEvents.applicationComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_applicationComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ApplicationComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ApplicationComparisonEvent
    target = ApplicationTarget()
    mothers = (ClassComparisonEvent, ApplicationEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "applicationComparisonEvent",
        "event": "application comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application comparison event",
        "classDescription": "class contained all basic information/functinality of an application comparison event"
    }
