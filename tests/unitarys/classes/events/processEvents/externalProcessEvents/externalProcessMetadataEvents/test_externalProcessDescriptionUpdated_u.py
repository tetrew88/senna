"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessDescriptionUpdated
    target = ExternalProcessTarget()
    mothers = (ProcessDescriptionUpdated, ExternalProcessMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "externalProcessMetadataEvent",
        "event": "external process description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process description updated event",
        "classDescription": "class contained all basic information/functinality of an external process description updated event"
    }
