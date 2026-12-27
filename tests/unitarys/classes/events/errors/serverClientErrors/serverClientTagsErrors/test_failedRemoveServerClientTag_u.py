"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.failedRemoveServerClientTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveServerClientTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveServerClientTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveServerClientTag
    target = ServerClientTarget()
    mothers = (ServerClientTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "serverClientTagsError",
        "event": "failed remove server client tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove server client tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove server client tag error"
    }
