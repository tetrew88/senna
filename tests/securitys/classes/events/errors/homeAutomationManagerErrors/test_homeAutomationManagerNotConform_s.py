"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerNotConform
    target = HomeAutomationManagerTarget()