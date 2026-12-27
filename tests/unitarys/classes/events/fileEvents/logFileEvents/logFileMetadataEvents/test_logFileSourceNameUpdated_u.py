"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileSourceNameUpdated
    target = LogFileTarget()
    mothers = (FileSourceNameUpdated, LogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "logFileMetadataEvent",
        "event": "log file source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file source name updated event",
        "classDescription": "class contained all basic information/functinality of a log file source name updated event"
    }
