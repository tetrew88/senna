"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.eventErrors.eventAccessErrors.eventAccessError import *
from tests.commons.commonTargetEventTests_u import *

class Test_eventAccessError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the EventAccessError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = EventAccessError
    target = EventTarget()
    mothers = (ClassAccessError, EventError)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "eventAccessError",
        "event": "event access error",
        "eventCode": 403,
        "eventLevel": 2,
        "description": "instance of event access error",
        "classDescription": "class contained all basic information/functinality of all event access error of the core"
    }
