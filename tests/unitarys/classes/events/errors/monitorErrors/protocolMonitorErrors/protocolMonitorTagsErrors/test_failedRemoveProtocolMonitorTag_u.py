"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorTagsErrors.failedRemoveProtocolMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveProtocolMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveProtocolMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveProtocolMonitorTag
    target = ProtocolMonitorTarget()
    mothers = (FailedRemoveMonitorTag, ProtocolMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "protocolMonitorTagsError",
        "event": "failed remove protocol monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove protocol monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove protocol monitor tag error"
    }
