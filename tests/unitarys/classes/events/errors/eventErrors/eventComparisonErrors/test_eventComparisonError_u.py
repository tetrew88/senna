"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventComparisonErrors.eventComparisonError import *
from tests.commons.commonOperationTests_u import *

class Test_eventComparisonError_u(CommonComparisonTests_u, unittest.TestCase):
    """
        testing class of the EventComparisonError

            heritage:
                CommonComparisonTests_u
    """

    eventClass = EventComparisonError
    target = EventTarget()
    mothers = (ClassComparisonError, EventError)
    defaultValues = {
        "comparedId": 0,
        "comparedClassUuid": "",
        "comparedClassName": "",
        "comparedClassId": 0,
        "comparedClassCode": 0,
        "eventType": "eventComparisonError",
        "event": "event comparison error",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of event comparison error",
        "classDescription": "class contained all basic information/functinality of all event comparison error of the core"
    }
