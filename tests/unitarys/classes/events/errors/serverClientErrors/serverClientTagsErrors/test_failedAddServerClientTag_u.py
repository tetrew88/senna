"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.failedAddServerClientTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddServerClientTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddServerClientTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddServerClientTag
    target = ServerClientTarget()
    mothers = (ServerClientTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "serverClientTagsError",
        "event": "failed add server client tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add server client tag error",
        "classDescription": "class contained all basic information/functinality of a failed add server client tag error"
    }
