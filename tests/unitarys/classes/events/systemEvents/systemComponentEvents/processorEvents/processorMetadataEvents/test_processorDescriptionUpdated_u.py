"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorDescriptionUpdated
    target = ProcessorTarget()
    mothers = (SystemComponentDescriptionUpdated, ProcessorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "processorMetadataEvent",
        "event": "processor description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor description updated event",
        "classDescription": "class contained all basic information/functinality of a processor description updated event"
    }
