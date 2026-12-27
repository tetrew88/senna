"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileExtraDataUpdated
    target = LogFileTarget()
    mothers = (FileExtraDataUpdated, LogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "logFileMetadataEvent",
        "event": "log file extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file extra data updated event",
        "classDescription": "class contained all basic information/functinality of a log file extra data updated event"
    }
