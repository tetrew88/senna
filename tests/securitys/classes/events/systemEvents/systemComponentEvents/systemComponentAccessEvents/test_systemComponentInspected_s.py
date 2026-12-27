"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentInspected import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemComponentInspected_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemComponentInspected

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemComponentInspected
    target = SystemComponentTarget()
