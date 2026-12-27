"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.failedInspectEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInspectEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInspectEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInspectEvent
    target = EventTarget()
    mothers = (EventAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "eventAccessError",
        "event": "failed inspect event",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed inspect event error",
        "classDescription": "class contained all basic information/functinality of a failed inspect event error"
    }
