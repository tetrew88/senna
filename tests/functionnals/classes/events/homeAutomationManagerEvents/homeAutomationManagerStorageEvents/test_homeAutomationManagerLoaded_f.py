"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerLoaded
    target = HomeAutomationManagerTarget()