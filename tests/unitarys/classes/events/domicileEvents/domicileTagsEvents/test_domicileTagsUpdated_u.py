"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileTagsUpdated
    target = DomicileTarget()
    mothers = (DomicileTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "domicileTagsEvent",
        "event": "domicile tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile tags updated event",
        "classDescription": "class contained all basic information/functinality of a domicile tags updated event"
    }