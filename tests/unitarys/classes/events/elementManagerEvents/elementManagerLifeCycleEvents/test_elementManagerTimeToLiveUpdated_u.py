"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerTimeToLiveUpdated
    target = ElementManagerTarget()
    mothers = (ElementManagerLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "elementManagerLifeCycleEvent",
        "event": "element manager time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager time to live updated event",
        "classDescription": "class contained all basic information/functinality of an element manager time to live updated event"
    }