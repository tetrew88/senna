"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessComparisonEvents.externalProcessComparisonEvent import *
from tests.commons.commonOperationTests_u import *

class Test_externalProcessComparisonEvent_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessComparisonEvent

            heritage:
                CommonComparisonTests_u
    """

    eventClass = ExternalProcessComparisonEvent
    target = ExternalProcessTarget()
    mothers = (ProcessComparisonEvent, ExternalProcessEvent)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "externalProcessComparisonEvent",
        "event": "external process comparison event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process comparison event",
        "classDescription": "class contained all basic information/functinality of an external process comparison event"
    }
