"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostExtraDataUpdated
    target = HostTarget()
    mothers = (HostMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "hostMetadataEvent",
        "event": "host extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host extra data updated event",
        "classDescription": "class contained all basic information/functinality of a host extra data updated event"
    }
