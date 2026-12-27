"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileSourceNameUpdated
    target = JsonLogFileTarget()
    mothers = (JsonFileSourceNameUpdated, LogFileSourceNameUpdated, JsonLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "jsonLogFileMetadataEvent",
        "event": "json log file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file source name updated event",
        "classDescription": "class contained all basic information/functinality of a json log file source name updated event"
    }
