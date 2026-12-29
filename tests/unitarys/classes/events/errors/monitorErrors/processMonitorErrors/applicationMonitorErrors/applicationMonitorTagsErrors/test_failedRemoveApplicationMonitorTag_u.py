"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.applicationMonitorErrors.applicationMonitorTagsErrors.failedRemoveApplicationMonitorTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveApplicationMonitorTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveApplicationMonitorTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveApplicationMonitorTag
    target = ApplicationMonitorTarget()
    mothers = (FailedRemoveProcessMonitorTag, ApplicationMonitorTagsError)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "applicationMonitorTagsError",
        "event": "failed remove application monitor tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove application monitor tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove application monitor tag error"
    }
