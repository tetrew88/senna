"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_elementManagerTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ElementManagerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ElementManagerTimeToLiveResetted
    target = ElementManagerTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ElementManagerTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "elementManagerLifeCycleEvent",
        "event": "element manager time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of element manager time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an element manager time to live resetted event"
    }