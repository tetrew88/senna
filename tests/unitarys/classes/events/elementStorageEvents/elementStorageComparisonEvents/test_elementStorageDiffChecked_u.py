"""extra import"""
import unittest

"""core imports"""
from classes.events.elementStorageEvents.elementStorageComparisonEvents.elementStorageDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_elementStorageDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ElementStorageDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ElementStorageDiffChecked
    target = ElementStorageTarget()
    mothers = (ElementStorageComparisonEvent,)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "elementStorageComparisonEvent",
        "event": "element storage diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element storage diff checked event",
        "classDescription": "class contained all basic information/functinality of an element storage diff checked event"
    }