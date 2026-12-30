"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_homeAutomationManagerAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the HomeAutomationManagerAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = HomeAutomationManagerAttributeNotConform
    target = HomeAutomationManagerTarget()