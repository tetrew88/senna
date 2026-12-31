"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolTimeToLiveResetted
    target = ProtocolTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (ProtocolTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "protocolLifeCycleEvent",
        "event": "protocol time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a protocol time to live resetted event"
    }