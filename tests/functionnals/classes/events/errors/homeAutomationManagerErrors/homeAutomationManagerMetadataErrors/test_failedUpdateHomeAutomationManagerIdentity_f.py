"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerMetadataErrors.failedUpdateHomeAutomationManagerIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateHomeAutomationManagerIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateHomeAutomationManagerIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateHomeAutomationManagerIdentity
    target = HomeAutomationManagerTarget()