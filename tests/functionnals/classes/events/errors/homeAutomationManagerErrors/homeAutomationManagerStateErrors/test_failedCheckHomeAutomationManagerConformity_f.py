"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerStateErrors.failedCheckHomeAutomationManagerConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckHomeAutomationManagerConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckHomeAutomationManagerConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckHomeAutomationManagerConformity
    target = HomeAutomationManagerTarget()