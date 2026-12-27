"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processMetadataEvents.processExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_processExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProcessExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProcessExtraDataUpdated
    target = ProcessTarget()
    mothers = (ProcessMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "processMetadataEvent",
        "event": "process extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of process extra data updated event",
        "classDescription": "class contained all basic information/functinality of a process extra data updated event"
    }
