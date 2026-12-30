"""extra import"""
import unittest

"""core imports"""
from classes.events.placeEvents.exteriorEvents.exteriorLifeCycleEvents.exteriorTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_exteriorTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExteriorTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExteriorTimeToLiveUpdated
    target = ExteriorTarget()
    mothers = (PlaceTimeToLiveUpdated, ExteriorLifeCycleEvent)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "exteriorLifeCycleEvent",
        "event": "exterior time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of exterior time to live updated event",
        "classDescription": "class contained all basic information/functinality of an exterior time to live updated event"
    }