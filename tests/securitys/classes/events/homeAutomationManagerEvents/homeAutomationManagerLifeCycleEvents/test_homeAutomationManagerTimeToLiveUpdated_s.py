"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerTimeToLiveUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerTimeToLiveUpdated
    target = HomeAutomationManagerTarget()