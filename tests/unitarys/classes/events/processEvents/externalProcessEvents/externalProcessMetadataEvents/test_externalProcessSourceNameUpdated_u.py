"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessSourceNameUpdated
    target = ExternalProcessTarget()
    mothers = (ProcessSourceNameUpdated, ExternalProcessMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "externalProcessMetadataEvent",
        "event": "external process source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process source name updated event",
        "classDescription": "class contained all basic information/functinality of an external process source name updated event"
    }
