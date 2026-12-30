"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileTagsEvent
    target = DomicileTarget()
    mothers = (ClassTagsEvent, DomicileEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "domicileTagsEvent",
        "event": "domicile tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile tags event",
        "classDescription": "class contained all basic information/functinality of a domicile tags event"
    }