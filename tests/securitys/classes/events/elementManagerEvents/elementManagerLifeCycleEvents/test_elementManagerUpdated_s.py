"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerUpdated
    target = ElementManagerTarget()