"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileTagAdded
    target = DomicileTarget()
    mothers = (DomicileTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "domicileTagsEvent",
        "event": "domicile tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile tag added event",
        "classDescription": "class contained all basic information/functinality of a domicile tag added event"
    }