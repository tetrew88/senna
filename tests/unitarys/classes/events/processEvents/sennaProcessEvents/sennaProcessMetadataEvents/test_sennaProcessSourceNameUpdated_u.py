"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessSourceNameUpdated
    target = SennaProcessTarget()
    mothers = (ProcessSourceNameUpdated, SennaProcessMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "sennaProcessMetadataEvent",
        "event": "senna process source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process source name updated event",
        "classDescription": "class contained all basic information/functinality of a senna process source name updated event"
    }
