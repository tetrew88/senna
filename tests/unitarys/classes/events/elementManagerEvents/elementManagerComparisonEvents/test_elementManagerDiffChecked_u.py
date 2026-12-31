"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerComparisonEvents.elementManagerDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_elementManagerDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ElementManagerDiffChecked
    target = ElementManagerTarget()
    mothers = (ElementManagerComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementManagerComparisonEvent",
        "event": "element manager diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager diff checked event",
        "classDescription": "class contained all basic information/functinality of an element manager diff checked event"
    }