"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.failedUpdateHomeAutomationManagerExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHomeAutomationManagerExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHomeAutomationManagerExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHomeAutomationManagerExtraData
    target = HomeAutomationManagerTarget()