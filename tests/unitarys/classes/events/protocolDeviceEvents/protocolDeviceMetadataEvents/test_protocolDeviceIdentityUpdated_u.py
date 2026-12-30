"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceIdentityUpdated
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "protocolDeviceMetadataEvent",
        "event": "protocol device identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device identity updated event",
        "classDescription": "class contained all basic information/functinality of a protocol device identity updated event"
    }