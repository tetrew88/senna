"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_elementManagerModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ElementManagerModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ElementManagerModificationDenied
    target = ElementManagerTarget()