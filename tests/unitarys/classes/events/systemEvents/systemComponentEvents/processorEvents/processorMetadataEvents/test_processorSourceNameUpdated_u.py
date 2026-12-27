"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorSourceNameUpdated
    target = ProcessorTarget()
    mothers = (SystemComponentSourceNameUpdated, ProcessorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "processorMetadataEvent",
        "event": "processor source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor source name updated event",
        "classDescription": "class contained all basic information/functinality of a processor source name updated event"
    }
