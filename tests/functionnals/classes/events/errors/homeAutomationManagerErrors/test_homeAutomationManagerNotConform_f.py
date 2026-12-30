"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.homeAutomationManagerErrors.homeAutomationManagerNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_homeAutomationManagerNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the HomeAutomationManagerNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = HomeAutomationManagerNotConform
    target = HomeAutomationManagerTarget()