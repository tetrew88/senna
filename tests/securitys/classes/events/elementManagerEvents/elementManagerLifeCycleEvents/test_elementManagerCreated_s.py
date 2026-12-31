"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerCreated
    target = ElementManagerTarget()