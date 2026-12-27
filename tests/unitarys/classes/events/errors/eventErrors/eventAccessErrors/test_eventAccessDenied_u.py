"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.eventAccessDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventAccessDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventAccessDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventAccessDenied
    target = EventTarget()
    mothers = (EventAccessError,)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "eventAccessError",
        "event": "event access denied",
        "eventCode": 403,
        "eventLevel": 3,
        "description": "instance of event access denied error",
        "classDescription": "class contained all basic information/functinality of an event access denied error"
    }
