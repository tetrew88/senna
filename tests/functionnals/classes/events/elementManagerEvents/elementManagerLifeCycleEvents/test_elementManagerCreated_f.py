"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerLifeCycleEvents.elementManagerCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerCreated
    target = ElementManagerTarget()