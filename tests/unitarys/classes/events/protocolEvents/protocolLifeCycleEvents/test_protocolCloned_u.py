"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolCloned import *
from tests.commons.commonOperationTests_u import *

class Test_protocolCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ProtocolCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ProtocolCloned
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "protocolLifeCycleEvent",
        "event": "protocol cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol cloned event",
        "classDescription": "class contained all basic information/functinality of a protocol cloned event"
    }