"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessIdentityUpdated
    target = SennaProcessTarget()
    mothers = (ProcessIdentityUpdated, SennaProcessMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "sennaProcessMetadataEvent",
        "event": "senna process identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process identity updated event",
        "classDescription": "class contained all basic information/functinality of a senna process identity updated event"
    }
