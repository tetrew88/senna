"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFilePathUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFilePathUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFilePathUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFilePathUpdated
    target = LogFileTarget()
    mothers = (FilePathUpdated, LogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "filePath",
        "eventType": "logFileMetadataEvent",
        "event": "log file path updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file path updated event",
        "classDescription": "class contained all basic information/functinality of a log file path updated event"
    }
