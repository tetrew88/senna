"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerDisabled import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerDisabled_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerDisabled

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerDisabled
    target = ElementManagerTarget()