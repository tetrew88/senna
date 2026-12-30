"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerStorageEvents.homeAutomationManagerRegistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerRegistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerRegistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerRegistered
    target = HomeAutomationManagerTarget()