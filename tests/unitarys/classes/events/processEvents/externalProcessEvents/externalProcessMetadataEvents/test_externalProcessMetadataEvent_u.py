"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessMetadataEvent
    target = ExternalProcessTarget()
    mothers = (ProcessMetadataEvent, ExternalProcessEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "externalProcessMetadataEvent",
        "event": "external process metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process metadata event",
        "classDescription": "class contained all basic information/functinality of an external process metadata event"
    }
