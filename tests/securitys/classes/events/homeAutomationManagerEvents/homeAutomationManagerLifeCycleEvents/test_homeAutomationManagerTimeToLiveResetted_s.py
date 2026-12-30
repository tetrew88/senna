"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerTimeToLiveResetted_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerTimeToLiveResetted
    target = HomeAutomationManagerTarget()