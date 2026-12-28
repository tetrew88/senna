"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessMetadataEvent
    target = SennaProcessTarget()
    mothers = (ProcessMetadataEvent, SennaProcessEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "sennaProcessMetadataEvent",
        "event": "senna process metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process metadata event",
        "classDescription": "class contained all basic information/functinality of a senna process metadata event"
    }
