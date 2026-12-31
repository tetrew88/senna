"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerDisabled
    target = ElementManagerTarget()