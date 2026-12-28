"""extra import"""
import unittest

"""core imports"""
from classes.events.applicationEvents.applicationAccessEvents.applicationInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_applicationInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ApplicationInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ApplicationInspected
    target = ApplicationTarget()
    mothers = (ApplicationAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "applicationAccessEvent",
        "event": "application inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of application inspected event",
        "classDescription": "class contained all basic information/functinality of an application inspected event"
    }
