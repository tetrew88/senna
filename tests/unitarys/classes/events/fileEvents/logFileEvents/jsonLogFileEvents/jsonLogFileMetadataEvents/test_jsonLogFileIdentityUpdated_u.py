"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileIdentityUpdated
    target = JsonLogFileTarget()
    mothers = (JsonFileIdentityUpdated, LogFileIdentityUpdated, JsonLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "jsonLogFileMetadataEvent",
        "event": "json log file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file identity updated event",
        "classDescription": "class contained all basic information/functinality of a json log file identity updated event"
    }
