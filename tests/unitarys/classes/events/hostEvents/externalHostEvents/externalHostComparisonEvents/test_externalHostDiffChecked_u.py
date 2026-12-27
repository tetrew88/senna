"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.externalHostEvents.externalHostComparisonEvents.externalHostDiffChecked import *
from tests.commons.commonOperationTests_u import *

class Test_externalHostDiffChecked_u(CommonDiffTests_u, unittest.TestCase):
    """
        testing class of the ExternalHostDiffChecked

            heritage:
                CommonDiffTests_u
    """

    eventClass = ExternalHostDiffChecked
    target = ExternalHostTarget()
    mothers = (HostDiffChecked, ExternalHostComparisonEvent)
    defaultValues = {
        "differences": {},
        "isEqual": True,
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalHostComparisonEvent",
        "event": "external host diff checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external host diff checked event",
        "classDescription": "class contained all basic information/functinality of an external host diff checked event"
    }
