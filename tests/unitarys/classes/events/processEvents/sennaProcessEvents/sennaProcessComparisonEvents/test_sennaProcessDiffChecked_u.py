"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessComparisonEvents.sennaProcessDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_sennaProcessDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = SennaProcessDiffChecked
    target = SennaProcessTarget()
    mothers = (ProcessDiffChecked, SennaProcessComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "sennaProcessComparisonEvent",
        "event": "senna process diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process diff checked event",
        "classDescription": "class contained all basic information/functinality of a senna process diff checked event"
    }
