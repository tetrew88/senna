"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.hostMetadataEvents.hostDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostDescriptionUpdated
    target = HostTarget()
    mothers = (HostMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "hostMetadataEvent",
        "event": "host description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host description updated event",
        "classDescription": "class contained all basic information/functinality of a host description updated event"
    }
