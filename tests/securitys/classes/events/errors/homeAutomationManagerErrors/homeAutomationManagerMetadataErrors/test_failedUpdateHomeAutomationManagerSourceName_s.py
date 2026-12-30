"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.failedUpdateHomeAutomationManagerSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateHomeAutomationManagerSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateHomeAutomationManagerSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateHomeAutomationManagerSourceName
    target = HomeAutomationManagerTarget()