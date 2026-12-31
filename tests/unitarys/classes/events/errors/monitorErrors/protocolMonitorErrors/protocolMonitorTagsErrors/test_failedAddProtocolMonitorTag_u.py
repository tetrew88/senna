"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorTagsErrors.failedAddProtocolMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddProtocolMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddProtocolMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddProtocolMonitorTag
    target = ProtocolMonitorTarget()
    mothers = (FailedAddMonitorTag, ProtocolMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "protocolMonitorTagsError",
        "event": "failed add protocol monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add protocol monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add protocol monitor tag error"
    }
