"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerLifeCycleEvents.homeAutomationManagerTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerTimeToLiveResetted
    target = HomeAutomationManagerTarget()