"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileTagRemoved
    target = DomicileTarget()
    mothers = (DomicileTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "domicileTagsEvent",
        "event": "domicile tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile tag removed event",
        "classDescription": "class contained all basic information/functinality of a domicile tag removed event"
    }