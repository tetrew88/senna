"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerTimeToLiveUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerTimeToLiveUpdated
    target = HomeAutomationManagerTarget()