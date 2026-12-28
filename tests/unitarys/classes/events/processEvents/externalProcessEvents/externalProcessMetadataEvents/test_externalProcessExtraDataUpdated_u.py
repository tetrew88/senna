"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessMetadataEvents.externalProcessExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_externalProcessExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ExternalProcessExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ExternalProcessExtraDataUpdated
    target = ExternalProcessTarget()
    mothers = (ProcessExtraDataUpdated, ExternalProcessMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "externalProcessMetadataEvent",
        "event": "external process extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of external process extra data updated event",
        "classDescription": "class contained all basic information/functinality of an external process extra data updated event"
    }
