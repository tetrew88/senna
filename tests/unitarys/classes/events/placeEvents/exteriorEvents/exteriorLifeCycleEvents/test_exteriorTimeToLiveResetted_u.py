"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorTimeToLiveResetted
    target = ExteriorTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (PlaceTimeToLiveResetted, ExteriorTimeToLiveUpdated)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "exteriorLifeCycleEvent",
        "event": "exterior time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior time to live resetted event",
        "classDescription": "class contained all basic information/functinality of an exterior time to live resetted event"
    }