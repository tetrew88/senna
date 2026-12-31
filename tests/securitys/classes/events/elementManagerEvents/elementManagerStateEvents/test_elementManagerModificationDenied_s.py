"""extra import"""
import unittest

"""core imports"""
from classes.events.elementManagerEvents.elementManagerStateEvents.elementManagerModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_elementManagerModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ElementManagerModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ElementManagerModificationDenied
    target = ElementManagerTarget()