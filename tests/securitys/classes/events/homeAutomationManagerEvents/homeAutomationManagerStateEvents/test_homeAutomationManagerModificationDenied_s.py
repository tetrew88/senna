"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerModificationDenied
    target = HomeAutomationManagerTarget()