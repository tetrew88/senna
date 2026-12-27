"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentComparisonEvents.systemComponentDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_systemComponentDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = SystemComponentDiffChecked
    target = SystemComponentTarget()
    mothers = (SystemComponentComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "systemComponentComparisonEvent",
        "event": "system component diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component diff checked event",
        "classDescription": "class contained all basic information/functinality of a system component diff checked event"
    }
