"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileComparisonEvents.domicileDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_domicileDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the DomicileDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = DomicileDiffChecked
    target = DomicileTarget()
    mothers = (DomicileComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "domicileComparisonEvent",
        "event": "domicile diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile diff checked event",
        "classDescription": "class contained all basic information/functinality of a domicile diff checked event"
    }