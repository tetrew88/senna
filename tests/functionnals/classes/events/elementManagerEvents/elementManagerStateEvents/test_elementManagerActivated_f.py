"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerActivated
    target = ElementManagerTarget()