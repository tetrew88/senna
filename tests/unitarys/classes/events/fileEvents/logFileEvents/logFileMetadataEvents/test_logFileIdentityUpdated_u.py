"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.logFileMetadataEvents.logFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_logFileIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the LogFileIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = LogFileIdentityUpdated
    target = LogFileTarget()
    mothers = (FileIdentityUpdated, LogFileMetadataEvent)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "logFileMetadataEvent",
        "event": "log file identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of log file identity updated event",
        "classDescription": "class contained all basic information/functinality of a log file identity updated event"
    }
