"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStateEvents.homeAutomationManagerModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerModificationDenied
    target = HomeAutomationManagerTarget()