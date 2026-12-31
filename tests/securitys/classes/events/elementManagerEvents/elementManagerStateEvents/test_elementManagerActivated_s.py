"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerActivated
    target = ElementManagerTarget()