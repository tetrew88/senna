"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_jsonLogFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the JsonLogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = JsonLogFileExtraDataUpdated
    target = JsonLogFileTarget()
    mothers = (JsonFileExtraDataUpdated, LogFileExtraDataUpdated, JsonLogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "jsonLogFileMetadataEvent",
        "event": "json log file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of json log file extra data updated event",
        "classDescription": "class contained all basic information/functinality of a json log file extra data updated event"
    }
