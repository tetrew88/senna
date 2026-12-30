"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerIdentityUpdated
    target = HomeAutomationManagerTarget()