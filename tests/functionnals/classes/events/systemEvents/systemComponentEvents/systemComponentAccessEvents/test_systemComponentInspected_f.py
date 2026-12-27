"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentAccessEvents.systemComponentInspected import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentInspected_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentInspected

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentInspected
    target = SystemComponentTarget()
