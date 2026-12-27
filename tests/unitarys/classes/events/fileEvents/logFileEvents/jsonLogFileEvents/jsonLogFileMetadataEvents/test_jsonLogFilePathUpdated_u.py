"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFilePathUpdated
    target = JsonLogFileTarget()
    mothers = (JsonFilePathUpdated, LogFilePathUpdated, JsonLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "jsonLogFileMetadataEvent",
        "event": "json log file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file path updated event",
        "classDescription": "class contained all basic information/functinality of a json log file path updated event"
    }
