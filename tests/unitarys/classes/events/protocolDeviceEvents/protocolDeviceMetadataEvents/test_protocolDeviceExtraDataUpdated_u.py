"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceExtraDataUpdated
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "protocolDeviceMetadataEvent",
        "event": "protocol device extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device extra data updated event",
        "classDescription": "class contained all basic information/functinality of a protocol device extra data updated event"
    }