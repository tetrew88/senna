"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.failedUpdateHomeAutomationManagerSourceName import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateHomeAutomationManagerSourceName_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateHomeAutomationManagerSourceName

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateHomeAutomationManagerSourceName
    target = HomeAutomationManagerTarget()
    mothers = (HomeAutomationManagerMetadataError,)
    defaultValues = {
        "metadataField": "sourceName",
        "modifiedKeys": ['sourceName'],
        "eventType": "homeAutomationManagerMetadataError",
        "event": "failed update home automation manager source name",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update home automation manager source name error",
        "classDescription": "class contained all basic information/functinality of a failed update home automation manager source name error"
    }