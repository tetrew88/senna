"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorTagsErrors.failedAddProcessMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddProcessMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddProcessMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddProcessMonitorTag
    target = ProcessMonitorTarget()
    mothers = (FailedAddMonitorTag, ProcessMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "processMonitorTagsError",
        "event": "failed add process monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add process monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add process monitor tag error"
    }
