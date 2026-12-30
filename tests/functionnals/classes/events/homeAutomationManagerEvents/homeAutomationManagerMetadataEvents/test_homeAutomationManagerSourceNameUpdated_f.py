"""extra import"""
import unittest

"""core imports"""
from classes.events.homeAutomationManagerEvents.homeAutomationManagerMetadataEvents.homeAutomationManagerSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerSourceNameUpdated
    target = HomeAutomationManagerTarget()