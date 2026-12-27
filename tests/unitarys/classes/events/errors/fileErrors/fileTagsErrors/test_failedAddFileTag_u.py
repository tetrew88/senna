"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.fileTagsErrors.failedAddFileTag import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedAddFileTag_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedAddFileTag

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedAddFileTag
    target = FileTarget()
    mothers = (FileTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "add",
        "eventType": "fileTagsError",
        "event": "failed add file tag",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed add file tag error",
        "classDescription": "class contained all basic information/functinality of a failed add file tag error"
    }
