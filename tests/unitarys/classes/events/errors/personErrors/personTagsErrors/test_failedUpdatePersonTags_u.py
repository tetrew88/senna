"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personErrors.personTagsErrors.failedUpdatePersonTags import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdatePersonTags_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdatePersonTags

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdatePersonTags
    target = PersonTarget()
    mothers = (PersonTagsError,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "update",
        "eventType": "personTagsError",
        "event": "failed update person tags",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update person tags error",
        "classDescription": "class contained all basic information/functinality of a failed update person tags error"
    }
