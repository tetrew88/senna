"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.failedUpdateServerClientTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateServerClientTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateServerClientTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateServerClientTags
    target = ServerClientTarget()
    mothers = (ServerClientTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "serverClientTagsError",
        "event": "failed update server client tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update server client tags error",
        "classDescription": "class contained all basic information/functinality of a failed update server client tags error"
    }
