"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_sennaProcessExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SennaProcessExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SennaProcessExtraDataUpdated
    target = SennaProcessTarget()
    mothers = (ProcessExtraDataUpdated, SennaProcessMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "sennaProcessMetadataEvent",
        "event": "senna process extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of senna process extra data updated event",
        "classDescription": "class contained all basic information/functinality of a senna process extra data updated event"
    }
