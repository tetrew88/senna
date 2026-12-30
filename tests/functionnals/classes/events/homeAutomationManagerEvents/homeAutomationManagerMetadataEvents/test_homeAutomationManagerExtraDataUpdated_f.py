"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerExtraDataUpdated
    target = HomeAutomationManagerTarget()