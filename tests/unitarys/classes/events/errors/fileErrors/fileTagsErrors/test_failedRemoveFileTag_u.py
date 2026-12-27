"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.failedRemoveFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedRemoveFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedRemoveFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedRemoveFileTag
    target = FileTarget()
    mothers = (FileTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "remove",
        "eventType": "fileTagsError",
        "event": "failed remove file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed remove file tag error",
        "classDescription": "class contained all basic information/functinality of a failed remove file tag error"
    }
