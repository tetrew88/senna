"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessComparisonEvents.externalProcessDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_externalProcessDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ExternalProcessDiffChecked
    target = ExternalProcessTarget()
    mothers = (ProcessDiffChecked, ExternalProcessComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalProcessComparisonEvent",
        "event": "external process diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process diff checked event",
        "classDescription": "class contained all basic information/functinality of an external process diff checked event"
    }
