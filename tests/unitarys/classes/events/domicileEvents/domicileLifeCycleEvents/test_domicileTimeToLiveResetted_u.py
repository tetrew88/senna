"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileLifeCycleEvents.domicileTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_domicileTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the DomicileTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = DomicileTimeToLiveResetted
    target = DomicileTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (DomicileTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "domicileLifeCycleEvent",
        "event": "domicile time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of domicile time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a domicile time to live resetted event"
    }