"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.failedAddApplicationMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddApplicationMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddApplicationMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddApplicationMonitorTag
    target = ApplicationMonitorTarget()
    mothers = (FailedAddProcessMonitorTag, ApplicationMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "applicationMonitorTagsError",
        "event": "failed add application monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add application monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed add application monitor tag error"
    }
