"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceLifeCycleEvents.protocolDeviceCloned import *
from tests.commons.commonOperationTests_u import *

class Test_protocolDeviceCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = ProtocolDeviceCloned
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "protocolDeviceLifeCycleEvent",
        "event": "protocol device cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device cloned event",
        "classDescription": "class contained all basic information/functinality of a protocol device cloned event"
    }