"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerSaved
    target = HomeAutomationManagerTarget()