"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerDescriptionUpdated
    target = HomeAutomationManagerTarget()