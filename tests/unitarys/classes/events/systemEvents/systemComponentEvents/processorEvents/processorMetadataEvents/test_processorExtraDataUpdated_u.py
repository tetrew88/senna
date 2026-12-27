"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.processorEvents.processorMetadataEvents.processorExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processorExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessorExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessorExtraDataUpdated
    target = ProcessorTarget()
    mothers = (SystemComponentExtraDataUpdated, ProcessorMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "processorMetadataEvent",
        "event": "processor extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of processor extra data updated event",
        "classDescription": "class contained all basic information/functinality of a processor extra data updated event"
    }
