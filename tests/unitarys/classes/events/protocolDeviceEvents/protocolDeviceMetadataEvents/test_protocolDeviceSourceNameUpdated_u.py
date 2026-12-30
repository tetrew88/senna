"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceSourceNameUpdated
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "protocolDeviceMetadataEvent",
        "event": "protocol device source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device source name updated event",
        "classDescription": "class contained all basic information/functinality of a protocol device source name updated event"
    }