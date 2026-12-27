"""extra import"""
import unittest

"""core imports"""
from classes.events.hostEvents.sennaHostEvents.sennaHostMetadataEvents.sennaHostExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaHostExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaHostExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaHostExtraDataUpdated
    target = SennaHostTarget()
    mothers = (HostExtraDataUpdated, SennaHostMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "sennaHostMetadataEvent",
        "event": "senna host extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna host extra data updated event",
        "classDescription": "class contained all basic information/functinality of a senna host extra data updated event"
    }
