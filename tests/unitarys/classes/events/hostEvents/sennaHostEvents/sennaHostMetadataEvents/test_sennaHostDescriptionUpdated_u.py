"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostDescriptionUpdated
    target = SennaHostTarget()
    mothers = (HostDescriptionUpdated, SennaHostMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "sennaHostMetadataEvent",
        "event": "senna host description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host description updated event",
        "classDescription": "class contained all basic information/functinality of a senna host description updated event"
    }
