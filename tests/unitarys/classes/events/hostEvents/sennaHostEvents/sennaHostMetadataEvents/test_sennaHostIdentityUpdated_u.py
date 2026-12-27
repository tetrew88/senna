"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostIdentityUpdated
    target = SennaHostTarget()
    mothers = (HostIdentityUpdated, SennaHostMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "sennaHostMetadataEvent",
        "event": "senna host identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host identity updated event",
        "classDescription": "class contained all basic information/functinality of a senna host identity updated event"
    }
