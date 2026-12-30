"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerLoaded import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerLoaded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerLoaded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerLoaded
    target = HomeAutomationManagerTarget()