"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.failedUpdateHomeAutomationManagerDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHomeAutomationManagerDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHomeAutomationManagerDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHomeAutomationManagerDescription
    target = HomeAutomationManagerTarget()