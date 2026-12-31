"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorTagsErrors.failedUpdateProtocolMonitorTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProtocolMonitorTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProtocolMonitorTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProtocolMonitorTags
    target = ProtocolMonitorTarget()
    mothers = (FailedUpdateMonitorTags, ProtocolMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "protocolMonitorTagsError",
        "event": "failed update protocol monitor tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update protocol monitor tags error",
        "classDescription": "class contained all basic information/functinality of a failed update protocol monitor tags error"
    }
