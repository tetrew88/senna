"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerAttributeNotConform
    target = HomeAutomationManagerTarget()