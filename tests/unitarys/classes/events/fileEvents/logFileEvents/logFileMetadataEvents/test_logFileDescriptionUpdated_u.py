"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileDescriptionUpdated
    target = LogFileTarget()
    mothers = (FileDescriptionUpdated, LogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "logFileMetadataEvent",
        "event": "log file description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file description updated event",
        "classDescription": "class contained all basic information/functinality of a log file description updated event"
    }
