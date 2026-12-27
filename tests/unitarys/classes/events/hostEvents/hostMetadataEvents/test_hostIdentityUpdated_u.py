"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostIdentityUpdated
    target = HostTarget()
    mothers = (HostMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "hostMetadataEvent",
        "event": "host identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host identity updated event",
        "classDescription": "class contained all basic information/functinality of a host identity updated event"
    }
