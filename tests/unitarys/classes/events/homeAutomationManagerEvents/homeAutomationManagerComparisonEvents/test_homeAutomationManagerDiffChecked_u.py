"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerComparisonEvents.homeAutomationManagerDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_homeAutomationManagerDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the HomeAutomationManagerDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = HomeAutomationManagerDiffChecked
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "homeAutomationManagerComparisonEvent",
        "event": "home automation manager diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of home automation manager diff checked event",
        "classDescription": "class contained all basic information/functinality of a home automation manager diff checked event"
    }