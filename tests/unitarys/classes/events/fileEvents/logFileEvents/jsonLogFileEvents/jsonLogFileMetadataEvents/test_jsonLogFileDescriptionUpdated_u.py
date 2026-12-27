"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileDescriptionUpdated
    target = JsonLogFileTarget()
    mothers = (JsonFileDescriptionUpdated, LogFileDescriptionUpdated, JsonLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "jsonLogFileMetadataEvent",
        "event": "json log file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file description updated event",
        "classDescription": "class contained all basic information/functinality of a json log file description updated event"
    }
