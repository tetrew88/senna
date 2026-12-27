"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorIdentityUpdated
    target = ProcessorTarget()
    mothers = (SystemComponentIdentityUpdated, ProcessorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "processorMetadataEvent",
        "event": "processor identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor identity updated event",
        "classDescription": "class contained all basic information/functinality of a processor identity updated event"
    }
