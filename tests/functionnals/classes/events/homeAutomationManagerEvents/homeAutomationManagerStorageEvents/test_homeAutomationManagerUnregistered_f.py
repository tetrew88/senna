"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerUnregistered
    target = HomeAutomationManagerTarget()