"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostSourceNameUpdated
    target = SennaHostTarget()
    mothers = (HostSourceNameUpdated, SennaHostMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "sennaHostMetadataEvent",
        "event": "senna host source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host source name updated event",
        "classDescription": "class contained all basic information/functinality of a senna host source name updated event"
    }
