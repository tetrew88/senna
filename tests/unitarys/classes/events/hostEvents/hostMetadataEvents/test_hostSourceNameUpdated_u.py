"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostSourceNameUpdated
    target = HostTarget()
    mothers = (HostMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "hostMetadataEvent",
        "event": "host source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host source name updated event",
        "classDescription": "class contained all basic information/functinality of a host source name updated event"
    }
